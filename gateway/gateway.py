"""Zero Trust Gateway - Main proxy and enforcement point"""
from fastapi import FastAPI, Request, HTTPException, Depends, Header
from fastapi.responses import JSONResponse
from typing import Optional, Dict
import httpx
import time
from datetime import datetime
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gateway.auth import AuthService
from policy_engine.policy_evaluator import PolicyEvaluator
from monitoring.logger import SecurityLogger

app = FastAPI(title="Zero Trust Gateway", version="1.0.0")

# Initialize components
policy_evaluator = PolicyEvaluator()
logger = SecurityLogger()

class GatewayService:
    """Main gateway service for Zero Trust enforcement"""
    
    def __init__(self):
        self.services_map = {
            "hr_system": "http://localhost:8001",
            "financial_system": "http://localhost:8002",
            "intern_portal": "http://localhost:8003",
            "file_share": "http://localhost:8004"
        }
    
    async def forward_request(self, service_name: str, path: str, 
                            method: str, headers: dict, body: dict = None):
        """Forward request to protected service"""
        if service_name not in self.services_map:
            raise HTTPException(status_code=404, detail=f"Service {service_name} not found")
        
        service_url = f"{self.services_map[service_name]}{path}"
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            try:
                print(f"[DEBUG] Forwarding {method} request to: {service_url}")
                
                if method == "GET":
                    response = await client.get(service_url, headers=headers)
                elif method == "POST":
                    response = await client.post(service_url, headers=headers, json=body)
                elif method == "PUT":
                    response = await client.put(service_url, headers=headers, json=body)
                elif method == "DELETE":
                    response = await client.delete(service_url, headers=headers)
                else:
                    raise HTTPException(status_code=405, detail="Method not allowed")
                
                response.raise_for_status()
                return response.json()
            except httpx.ConnectError as e:
                logger.log_error(f"Connection failed to {service_url}: {str(e)}")
                raise HTTPException(status_code=503, detail=f"Service {service_name} unavailable")
            except httpx.TimeoutException as e:
                logger.log_error(f"Timeout connecting to {service_url}: {str(e)}")
                raise HTTPException(status_code=504, detail=f"Service {service_name} timeout")
            except httpx.RequestError as e:
                logger.log_error(f"Service request failed to {service_url}: {str(e)}")
                raise HTTPException(status_code=503, detail="Service unavailable")
            except Exception as e:
                logger.log_error(f"Unexpected error forwarding to {service_url}: {str(e)}")
                raise HTTPException(status_code=500, detail="Internal server error")

gateway_service = GatewayService()

@app.middleware("http")
async def zero_trust_middleware(request: Request, call_next):
    """Zero Trust enforcement middleware"""
    start_time = time.time()
    
    # Skip auth for health check and login endpoints
    if request.url.path in ["/health", "/api/auth/login", "/docs", "/openapi.json"]:
        response = await call_next(request)
        return response
    
    # Extract token from Authorization header
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        logger.log_access_denied(
            user_id="unknown",
            service="gateway",
            reason="Missing or invalid authorization header",
            source_ip=request.client.host
        )
        return JSONResponse(
            status_code=401,
            content={"detail": "Missing or invalid authorization header"}
        )
    
    token = auth_header.split(" ")[1]
    token_data = AuthService.decode_token(token)
    
    if not token_data:
        logger.log_access_denied(
            user_id="unknown",
            service="gateway",
            reason="Invalid or expired token",
            source_ip=request.client.host
        )
        return JSONResponse(
            status_code=401,
            content={"detail": "Invalid or expired token"}
        )
    
    # Add user context to request state
    request.state.user_id = token_data.get("user_id")
    request.state.role = token_data.get("role")
    request.state.trust_score = token_data.get("trust_score")
    request.state.mfa_verified = token_data.get("mfa_verified", False)
    
    # Process request
    response = await call_next(request)
    
    # Log response time
    process_time = (time.time() - start_time) * 1000
    response.headers["X-Process-Time"] = f"{process_time:.2f}ms"
    
    return response

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "Zero Trust Gateway"
    }

@app.api_route("/api/proxy/{service_name}/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy_request(
    service_name: str,
    path: str,
    request: Request,
    device_id: Optional[str] = Header(None, alias="X-Device-ID"),
    location: Optional[str] = Header(None, alias="X-Location")
):
    """
    Main proxy endpoint for all service requests
    Enforces Zero Trust policy before forwarding
    """
    start_time = time.time()
    
    # Extract user context from request state (set by middleware)
    user_id = request.state.user_id
    role = request.state.role
    trust_score = request.state.trust_score
    mfa_verified = request.state.mfa_verified
    
    # Get device_id from header or set default
    if not device_id:
        device_id = "unknown-device"
    
    # Get location from header or set default
    if not location:
        location = "unknown"
    
    # Evaluate policy
    policy_decision = await policy_evaluator.evaluate_access(
        user_id=user_id,
        role=role,
        trust_score=trust_score,
        device_id=device_id,
        service_name=service_name,
        action=request.method,
        location=location,
        source_ip=request.client.host,
        mfa_verified=mfa_verified
    )
    
    # Calculate response time
    response_time = (time.time() - start_time) * 1000
    
    # Log access attempt
    logger.log_access_attempt(
        user_id=user_id,
        device_id=device_id,
        service_name=service_name,
        action=request.method,
        decision=policy_decision["decision"],
        reason=policy_decision.get("reason", ""),
        source_ip=request.client.host,
        location=location,
        trust_score=trust_score,
        risk_score=policy_decision.get("risk_score", 0),
        response_time=response_time
    )
    
    # Check decision
    if policy_decision["decision"] == "DENY":
        raise HTTPException(
            status_code=403,
            detail={
                "decision": "DENY",
                "reason": policy_decision.get("reason", "Access denied by policy"),
                "timestamp": datetime.utcnow().isoformat()
            }
        )
    
    # Forward request to service
    body = await request.json() if request.method in ["POST", "PUT"] else None
    
    try:
        service_response = await gateway_service.forward_request(
            service_name=service_name,
            path=f"/{path}",
            method=request.method,
            headers=dict(request.headers),
            body=body
        )
        
        return {
            "decision": policy_decision["decision"],
            "data": service_response,
            "metadata": {
                "user_id": user_id,
                "service": service_name,
                "timestamp": datetime.utcnow().isoformat(),
                "response_time_ms": response_time
            }
        }
    except Exception as e:
        logger.log_error(f"Request forwarding failed: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")

@app.get("/api/gateway/stats")
async def get_gateway_stats(request: Request):
    """Get gateway statistics"""
    return {
        "total_requests": logger.get_total_requests(),
        "allowed_requests": logger.get_allowed_requests(),
        "denied_requests": logger.get_denied_requests(),
        "timestamp": datetime.utcnow().isoformat()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
