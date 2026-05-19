"""Database models for Zero Trust Simulator"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Text, JSON
from datetime import datetime
from .database import Base

class User(Base):
    """User identity model"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False)  # employee, manager, intern, finance
    department = Column(String)
    trust_score = Column(Float, default=0.5)
    mfa_enabled = Column(Boolean, default=False)
    mfa_secret = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime, nullable=True)
    risk_factors = Column(JSON, default=list)

class Device(Base):
    """Device posture model"""
    __tablename__ = "devices"
    
    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String, unique=True, index=True, nullable=False)
    device_name = Column(String)
    device_type = Column(String)  # laptop, mobile, tablet
    owner_user_id = Column(String, index=True)
    encryption_enabled = Column(Boolean, default=False)
    firewall_active = Column(Boolean, default=False)
    antivirus_updated = Column(Boolean, default=False)
    os_patched = Column(Boolean, default=False)
    os_version = Column(String)
    is_compliant = Column(Boolean, default=False)
    risk_score = Column(Float, default=50.0)
    last_seen = Column(DateTime, default=datetime.utcnow)
    registered_at = Column(DateTime, default=datetime.utcnow)

class AccessLog(Base):
    """Access request logs"""
    __tablename__ = "access_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    user_id = Column(String, index=True, nullable=False)
    device_id = Column(String, index=True, nullable=False)
    service_name = Column(String, index=True, nullable=False)
    action = Column(String)  # GET, POST, PUT, DELETE
    source_ip = Column(String)
    location = Column(String)
    decision = Column(String, nullable=False)  # ALLOW, DENY, RESTRICT
    reason = Column(Text)
    user_trust_score = Column(Float)
    device_risk_score = Column(Float)
    overall_risk_score = Column(Float)
    policy_evaluated = Column(String)
    response_time_ms = Column(Float)

class Policy(Base):
    """Policy definitions"""
    __tablename__ = "policies"
    
    id = Column(Integer, primary_key=True, index=True)
    policy_name = Column(String, unique=True, index=True, nullable=False)
    service_name = Column(String, index=True, nullable=False)
    min_user_trust = Column(Float, default=0.5)
    max_risk_score = Column(Float, default=50.0)
    require_device_compliance = Column(Boolean, default=True)
    require_mfa = Column(Boolean, default=False)
    allowed_roles = Column(JSON, default=list)
    blocked_locations = Column(JSON, default=list)
    time_restrictions = Column(JSON, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ThreatIntelligence(Base):
    """Threat intelligence data"""
    __tablename__ = "threat_intelligence"
    
    id = Column(Integer, primary_key=True, index=True)
    indicator_type = Column(String, index=True)  # ip, user, device, domain
    indicator_value = Column(String, index=True, nullable=False)
    threat_type = Column(String)  # malware, phishing, suspicious_activity
    severity = Column(String)  # low, medium, high, critical
    confidence_score = Column(Float, default=0.5)
    description = Column(Text)
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
