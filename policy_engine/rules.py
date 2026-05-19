"""Policy rules and helper functions"""
from typing import List, Set
import re

class PolicyRules:
    """Policy rules and validation logic"""
    
    def __init__(self):
        # Simulated threat intelligence database
        self.threat_intel = {
            "malicious_ips": {
                "192.168.1.100", "10.0.0.99", "203.0.113.0",
                "198.51.100.0", "192.0.2.0"
            },
            "suspicious_users": {
                "hacker123", "malicious_user", "compromised001"
            },
            "compromised_devices": {
                "device-malware-001", "infected-laptop", "compromised-mobile"
            }
        }
    
    @staticmethod
    def check_role_authorization(user_role: str, allowed_roles: List[str]) -> bool:
        """Check if user role is authorized"""
        return user_role in allowed_roles
    
    @staticmethod
    def validate_trust_score(trust_score: float, min_trust: float) -> bool:
        """Validate user trust score meets minimum requirement"""
        return trust_score >= min_trust
    
    @staticmethod
    def validate_risk_score(risk_score: float, max_risk: float) -> bool:
        """Validate risk score is within acceptable limit"""
        return risk_score <= max_risk
    
    def check_threat_intelligence(self, user_id: str, device_id: str, 
                                 source_ip: str) -> bool:
        """Check if user, device, or IP is flagged in threat intelligence"""
        if user_id in self.threat_intel["suspicious_users"]:
            return True
        if device_id in self.threat_intel["compromised_devices"]:
            return True
        if source_ip in self.threat_intel["malicious_ips"]:
            return True
        return False
    
    @staticmethod
    def validate_location(location: str, blocked_locations: List[str]) -> bool:
        """Check if location is blocked"""
        return location not in blocked_locations
    
    @staticmethod
    def validate_time_window(current_hour: int, start_hour: int, end_hour: int) -> bool:
        """Check if current time is within allowed window"""
        return start_hour <= current_hour <= end_hour
    
    @staticmethod
    def calculate_dynamic_risk(base_risk: float, trust_score: float, 
                              compliance_score: float) -> float:
        """Calculate dynamic risk score"""
        # Lower trust = higher risk
        trust_risk = (1.0 - trust_score) * 30
        
        # Lower compliance = higher risk
        compliance_risk = (1.0 - compliance_score) * 40
        
        # Combine scores
        total_risk = base_risk + trust_risk + compliance_risk
        
        return min(100.0, total_risk)
    
    @staticmethod
    def evaluate_mfa_requirement(requires_mfa: bool, mfa_verified: bool) -> bool:
        """Check if MFA requirement is satisfied"""
        if requires_mfa:
            return mfa_verified
        return True
    
    def add_threat_indicator(self, indicator_type: str, value: str):
        """Add new threat indicator"""
        if indicator_type == "ip":
            self.threat_intel["malicious_ips"].add(value)
        elif indicator_type == "user":
            self.threat_intel["suspicious_users"].add(value)
        elif indicator_type == "device":
            self.threat_intel["compromised_devices"].add(value)
    
    def remove_threat_indicator(self, indicator_type: str, value: str):
        """Remove threat indicator"""
        if indicator_type == "ip" and value in self.threat_intel["malicious_ips"]:
            self.threat_intel["malicious_ips"].remove(value)
        elif indicator_type == "user" and value in self.threat_intel["suspicious_users"]:
            self.threat_intel["suspicious_users"].remove(value)
        elif indicator_type == "device" and value in self.threat_intel["compromised_devices"]:
            self.threat_intel["compromised_devices"].remove(value)
