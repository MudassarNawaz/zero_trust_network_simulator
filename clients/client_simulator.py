"""Client Simulator - Simulates users/devices making requests"""
import httpx
import asyncio
from typing import Dict, Optional
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from gateway.auth import AuthService

class ZeroTrustClient:
    """Client simulator with identity and token management"""
    
    def __init__(
        self,
        user_id: str,
        role: str,
        trust_score: float,
        device_id: str,
        gateway_url: str = "http://localhost:8000"
    ):
        self.user_id = user_id
        self.role = role
        self.trust_score = trust_score
        self.device_id = device_id
        self.gateway_url = gateway_url
        self.token = None
        self.client = httpx.AsyncClient(timeout=30.0)
    
    def authenticate(self, mfa_verified: bool = False) -> str:
        """Get authentication token"""
        self.token = AuthService.generate_user_token(
            user_id=self.user_id,
            role=self.role,
            trust_score=self.trust_score,
            mfa_verified=mfa_verified
        )
        return self.token
    
    def _get_headers(self, location: str = "office") -> Dict[str, str]:
        """Get request headers with token and device info"""
        if not self.token:
            raise ValueError("Client not authenticated. Call authenticate() first.")
        
        return {
            "Authorization": f"Bearer {self.token}",
            "X-Device-ID": self.device_id,
            "X-Location": location,
            "Content-Type": "application/json"
        }
    
    async def request_access(
        self,
        service_name: str,
        path: str = "",
        method: str = "GET",
        data: Optional[Dict] = None,
        location: str = "office"
    ) -> Dict:
        """Make access request through gateway"""
        url = f"{self.gateway_url}/api/proxy/{service_name}/{path}"
        headers = self._get_headers(location)
        
        try:
            if method == "GET":
                response = await self.client.get(url, headers=headers)
            elif method == "POST":
                response = await self.client.post(url, headers=headers, json=data or {})
            elif method == "PUT":
                response = await self.client.put(url, headers=headers, json=data or {})
            elif method == "DELETE":
                response = await self.client.delete(url, headers=headers)
            else:
                return {"error": f"Unsupported method: {method}"}
            
            if response.status_code == 200:
                return {
                    "success": True,
                    "status_code": response.status_code,
                    "response": response.json()
                }
            else:
                return {
                    "success": False,
                    "status_code": response.status_code,
                    "error": response.json()
                }
        
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }
    
    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()

class ClientSimulator:
    """Simulator for multiple clients with different profiles"""
    
    def __init__(self, gateway_url: str = "http://localhost:8000"):
        self.gateway_url = gateway_url
        self.clients = {}
        self._setup_clients()
    
    def _setup_clients(self):
        """Setup different client profiles"""
        # Employee with high trust
        self.clients["employee_high_trust"] = {
            "user_id": "employee245",
            "role": "employee",
            "trust_score": 0.9,
            "device_id": "laptop-compliant",
            "description": "Trusted employee with compliant device"
        }
        
        # Manager with very high trust
        self.clients["manager"] = {
            "user_id": "manager101",
            "role": "manager",
            "trust_score": 0.95,
            "device_id": "laptop-compliant",
            "description": "Manager with full access"
        }
        
        # Intern with moderate trust
        self.clients["intern"] = {
            "user_id": "intern001",
            "role": "intern",
            "trust_score": 0.7,
            "device_id": "mobile-compliant",
            "description": "Intern with limited access"
        }
        
        # Employee with non-compliant device
        self.clients["employee_non_compliant"] = {
            "user_id": "employee123",
            "role": "employee",
            "trust_score": 0.85,
            "device_id": "laptop-non-compliant",
            "description": "Employee with non-compliant device"
        }
        
        # Suspicious user
        self.clients["suspicious"] = {
            "user_id": "hacker123",
            "role": "employee",
            "trust_score": 0.3,
            "device_id": "unknown-device",
            "description": "Suspicious user with low trust"
        }
    
    def get_client(self, profile_name: str, mfa_verified: bool = False) -> ZeroTrustClient:
        """Get client instance for a profile"""
        if profile_name not in self.clients:
            raise ValueError(f"Unknown client profile: {profile_name}")
        
        profile = self.clients[profile_name]
        client = ZeroTrustClient(
            user_id=profile["user_id"],
            role=profile["role"],
            trust_score=profile["trust_score"],
            device_id=profile["device_id"],
            gateway_url=self.gateway_url
        )
        client.authenticate(mfa_verified=mfa_verified)
        return client
    
    def list_profiles(self):
        """List all available client profiles"""
        return {
            name: {
                "user_id": prof["user_id"],
                "role": prof["role"],
                "trust_score": prof["trust_score"],
                "device_id": prof["device_id"],
                "description": prof["description"]
            }
            for name, prof in self.clients.items()
        }


