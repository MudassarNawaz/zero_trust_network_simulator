"""Policy evaluation engine with RBAC and ABAC support"""
from typing import Dict, List, Optional
from datetime import datetime, time as dt_time
import json
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from policy_engine.rules import PolicyRules

class PolicyEvaluator:
    """Main policy evaluation engine implementing Zero Trust principles"""
    
    def __init__(self):
        self.rules = PolicyRules()
        self.policies = self._load_policies()
    
    def _load_policies(self) -> Dict:
        """Load policy definitions"""
        return {
            "hr_system": {
                "service_name": "Human Resources Portal",
                "min_user_trust": 0.7,
                "max_risk_score": 40.0,
                "require_device_compliance": True,
                "require_mfa": False,
                "allowed_roles": ["employee", "manager", "finance"],
                "blocked_locations": ["high_risk_country", "suspicious"],
                "allowed_actions": ["GET", "POST"],
                "sensitivity": "high"
            },
            "financial_system": {
                "service_name": "Financial Management System",
                "min_user_trust": 0.85,
                "max_risk_score": 25.0,
                "require_device_compliance": True,
                "require_mfa": True,
                "allowed_roles": ["manager", "finance"],
                "blocked_locations": ["high_risk_country", "public_wifi", "suspicious"],
                "time_restrictions": {"start_hour": 6, "end_hour": 20},
                "allowed_actions": ["GET", "POST", "PUT"],
                "sensitivity": "critical"
            },
            "intern_portal": {
                "service_name": "Intern Resources Portal",
                "min_user_trust": 0.5,
                "max_risk_score": 60.0,
                "require_device_compliance": True,
                "require_mfa": False,
                "allowed_roles": ["intern", "employee", "manager"],
                "blocked_locations": ["high_risk_country"],
                "allowed_actions": ["GET"],
                "sensitivity": "low"
            },
            "file_share": {
                "service_name": "Corporate File Share",
                "min_user_trust": 0.6,
                "max_risk_score": 50.0,
                "require_device_compliance": True,
                "require_mfa": False,
                "allowed_roles": ["employee", "manager", "finance"],
                "blocked_locations": ["high_risk_country", "suspicious"],
                "allowed_actions": ["GET", "POST", "DELETE"],
                "sensitivity": "medium"
            }
        }
    
    async def evaluate_access(
        self,
        user_id: str,
        role: str,
        trust_score: float,
        device_id: str,
        service_name: str,
        action: str,
        location: str,
        source_ip: str,
        mfa_verified: bool = False
    ) -> Dict:
        """
        Evaluate access request against Zero Trust policies
        Returns decision: ALLOW, DENY, or RESTRICT
        """
        
        # Check if service exists
        if service_name not in self.policies:
            return {
                "decision": "DENY",
                "reason": f"Service '{service_name}' not found in policy definitions",
                "risk_score": 100.0
            }
        
        policy = self.policies[service_name]
        deny_reasons = []
        risk_score = 0.0
        
        # 1. Role-Based Access Control (RBAC)
        if not self.rules.check_role_authorization(role, policy["allowed_roles"]):
            deny_reasons.append(f"Role '{role}' not authorized for {service_name}")
            risk_score += 30.0
        
        # 2. Trust Score Check
        if trust_score < policy["min_user_trust"]:
            deny_reasons.append(
                f"User trust score {trust_score:.2f} below minimum {policy['min_user_trust']}"
            )
            risk_score += 25.0
        
        # 3. MFA Requirement
        if policy["require_mfa"] and not mfa_verified:
            deny_reasons.append("Multi-factor authentication required but not verified")
            risk_score += 20.0
        
        # 4. Location-Based Access Control
        if location in policy["blocked_locations"]:
            deny_reasons.append(f"Access from blocked location: {location}")
            risk_score += 35.0
        
        # 5. Time-Based Access Control
        if "time_restrictions" in policy:
            current_hour = datetime.now().hour
            restrictions = policy["time_restrictions"]
            if not (restrictions["start_hour"] <= current_hour <= restrictions["end_hour"]):
                deny_reasons.append(
                    f"Access outside allowed hours ({restrictions['start_hour']}:00 - {restrictions['end_hour']}:00)"
                )
                risk_score += 15.0
        
        # 6. Action Authorization
        if action not in policy["allowed_actions"]:
            deny_reasons.append(f"Action '{action}' not allowed on {service_name}")
            risk_score += 20.0
        
        # 7. Device Compliance (simulated - in real implementation, check device status)
        # For now, we'll assume device compliance based on device_id pattern
        if policy["require_device_compliance"]:
            if "unknown" in device_id.lower() or "non-compliant" in device_id.lower():
                deny_reasons.append(f"Device '{device_id}' is not compliant")
                risk_score += 30.0
        
        # 8. Threat Intelligence Check (simulated)
        if self.rules.check_threat_intelligence(user_id, device_id, source_ip):
            deny_reasons.append("Threat intelligence indicates malicious activity")
            risk_score += 50.0
        
        # Calculate dynamic trust score adjustment
        risk_score = min(100.0, risk_score + (1.0 - trust_score) * 20)
        
        # Make final decision
        if deny_reasons:
            return {
                "decision": "DENY",
                "reason": "; ".join(deny_reasons),
                "risk_score": risk_score,
                "policy_evaluated": service_name,
                "timestamp": datetime.utcnow().isoformat()
            }
        
        # Check overall risk score
        if risk_score > policy["max_risk_score"]:
            return {
                "decision": "DENY",
                "reason": f"Overall risk score {risk_score:.2f} exceeds maximum {policy['max_risk_score']}",
                "risk_score": risk_score,
                "policy_evaluated": service_name,
                "timestamp": datetime.utcnow().isoformat()
            }
        
        # Access granted
        return {
            "decision": "ALLOW",
            "reason": "All policy checks passed",
            "risk_score": risk_score,
            "policy_evaluated": service_name,
            "restrictions": self._get_restrictions(policy, trust_score),
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def _get_restrictions(self, policy: Dict, trust_score: float) -> List[str]:
        """Get any restrictions based on trust score and policy"""
        restrictions = []
        
        if trust_score < 0.8 and policy["sensitivity"] in ["high", "critical"]:
            restrictions.append("Enhanced monitoring enabled")
        
        if trust_score < 0.7:
            restrictions.append("Limited data access")
        
        return restrictions
    
    def get_policy(self, service_name: str) -> Optional[Dict]:
        """Get policy for a specific service"""
        return self.policies.get(service_name)
    
    def update_policy(self, service_name: str, policy_updates: Dict) -> bool:
        """Update policy for a service"""
        if service_name in self.policies:
            self.policies[service_name].update(policy_updates)
            return True
        return False
    
    def add_policy(self, service_name: str, policy: Dict) -> bool:
        """Add new policy"""
        if service_name not in self.policies:
            self.policies[service_name] = policy
            return True
        return False
