"""Security logging and monitoring system"""
import logging
import json
from datetime import datetime
from typing import Dict, Optional
import os
from pathlib import Path

class SecurityLogger:
    """Centralized security logging for Zero Trust system"""
    
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # Statistics
        self.stats = {
            "total_requests": 0,
            "allowed_requests": 0,
            "denied_requests": 0,
            "restricted_requests": 0
        }
        
        # Configure loggers
        self._setup_loggers()
    
    def _setup_loggers(self):
        """Setup different log streams"""
        
        # Access log
        self.access_logger = self._create_logger(
            "access",
            self.log_dir / "access.log"
        )
        
        # Security events log
        self.security_logger = self._create_logger(
            "security",
            self.log_dir / "security.log"
        )
        
        # Error log
        self.error_logger = self._create_logger(
            "error",
            self.log_dir / "error.log"
        )
        
        # Audit log
        self.audit_logger = self._create_logger(
            "audit",
            self.log_dir / "audit.log"
        )
    
    def _create_logger(self, name: str, log_file: Path) -> logging.Logger:
        """Create a logger with file handler"""
        logger = logging.getLogger(name)
        logger.setLevel(logging.INFO)
        
        # Remove existing handlers
        logger.handlers.clear()
        
        # File handler
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        
        logger.addHandler(file_handler)
        
        # Also log to console
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
        
        return logger
    
    def log_access_attempt(
        self,
        user_id: str,
        device_id: str,
        service_name: str,
        action: str,
        decision: str,
        reason: str,
        source_ip: str,
        location: str,
        trust_score: float,
        risk_score: float,
        response_time: float
    ):
        """Log access attempt with full context"""
        self.stats["total_requests"] += 1
        
        if decision == "ALLOW":
            self.stats["allowed_requests"] += 1
        elif decision == "DENY":
            self.stats["denied_requests"] += 1
        elif decision == "RESTRICT":
            self.stats["restricted_requests"] += 1
        
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "access_attempt",
            "user_id": user_id,
            "device_id": device_id,
            "service_name": service_name,
            "action": action,
            "decision": decision,
            "reason": reason,
            "source_ip": source_ip,
            "location": location,
            "trust_score": trust_score,
            "risk_score": risk_score,
            "response_time_ms": response_time
        }
        
        self.access_logger.info(json.dumps(log_entry))
        
        # Also log to security logger if denied
        if decision == "DENY":
            self.security_logger.warning(
                f"Access DENIED: User={user_id}, Service={service_name}, Reason={reason}"
            )
    
    def log_access_denied(
        self,
        user_id: str,
        service: str,
        reason: str,
        source_ip: str,
        device_id: Optional[str] = None
    ):
        """Log denied access attempt"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "access_denied",
            "user_id": user_id,
            "device_id": device_id,
            "service": service,
            "reason": reason,
            "source_ip": source_ip
        }
        
        self.security_logger.warning(json.dumps(log_entry))
    
    def log_authentication(
        self,
        user_id: str,
        success: bool,
        method: str,
        source_ip: str,
        mfa_used: bool = False
    ):
        """Log authentication attempt"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "authentication",
            "user_id": user_id,
            "success": success,
            "method": method,
            "mfa_used": mfa_used,
            "source_ip": source_ip
        }
        
        logger = self.access_logger if success else self.security_logger
        logger.info(json.dumps(log_entry))
    
    def log_policy_change(
        self,
        admin_user: str,
        service_name: str,
        change_type: str,
        details: Dict
    ):
        """Log policy modification"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "policy_change",
            "admin_user": admin_user,
            "service_name": service_name,
            "change_type": change_type,
            "details": details
        }
        
        self.audit_logger.info(json.dumps(log_entry))
    
    def log_threat_detected(
        self,
        threat_type: str,
        indicator: str,
        severity: str,
        details: Dict
    ):
        """Log threat detection"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "threat_detected",
            "threat_type": threat_type,
            "indicator": indicator,
            "severity": severity,
            "details": details
        }
        
        self.security_logger.critical(json.dumps(log_entry))
    
    def log_error(self, error_message: str, details: Optional[Dict] = None):
        """Log error"""
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "error",
            "message": error_message,
            "details": details or {}
        }
        
        self.error_logger.error(json.dumps(log_entry))
    
    def get_total_requests(self) -> int:
        """Get total number of requests"""
        return self.stats["total_requests"]
    
    def get_allowed_requests(self) -> int:
        """Get number of allowed requests"""
        return self.stats["allowed_requests"]
    
    def get_denied_requests(self) -> int:
        """Get number of denied requests"""
        return self.stats["denied_requests"]
    
    def get_statistics(self) -> Dict:
        """Get all statistics"""
        return {
            **self.stats,
            "allow_rate": (
                self.stats["allowed_requests"] / self.stats["total_requests"] * 100
                if self.stats["total_requests"] > 0 else 0
            ),
            "deny_rate": (
                self.stats["denied_requests"] / self.stats["total_requests"] * 100
                if self.stats["total_requests"] > 0 else 0
            )
        }
