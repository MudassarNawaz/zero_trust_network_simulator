# Zero Trust Network Simulator - Complete Project Documentation

## 📋 Table of Contents
1. [Project Overview](#project-overview)
2. [Architecture](#architecture)
3. [Core Concepts](#core-concepts)
4. [File Structure](#file-structure)
5. [Component Details](#component-details)
6. [How It Works](#how-it-works)
7. [Security Policies](#security-policies)
8. [Access Control Matrix](#access-control-matrix)
9. [Setup and Installation](#setup-and-installation)
10. [Usage Guide](#usage-guide)
11. [Testing](#testing)

---

## 📖 Project Overview

The **Zero Trust Network Simulator** is a comprehensive implementation of Zero Trust security principles following NIST guidelines. It demonstrates how modern organizations implement "Never Trust, Always Verify" architecture with continuous authentication, authorization, and monitoring.

### Key Features
- **JWT-based Authentication**: Secure token-based authentication system
- **Role-Based Access Control (RBAC)**: Hierarchical role management
- **Attribute-Based Access Control (ABAC)**: Dynamic policy evaluation
- **Trust Scoring**: Continuous risk assessment
- **Policy Engine**: Sophisticated rule evaluation system
- **Real-time Monitoring**: Comprehensive logging and auditing
- **Multi-layered Security**: Defense in depth approach

### Technology Stack
- **Backend Framework**: FastAPI (Python)
- **Authentication**: JWT (JSON Web Tokens) with PyJWT
- **Password Hashing**: bcrypt via passlib
- **Database**: SQLite with SQLAlchemy ORM
- **HTTP Client**: httpx for async requests
- **Monitoring**: Custom logging with python-json-logger

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                      CLIENT LAYER                            │
│  (Users/Devices with Identity & Trust Scores)               │
└─────────────────────┬───────────────────────────────────────┘
                      │ JWT Token + Context Headers
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   GATEWAY (Port 8000)                        │
│  • Token Validation          • Request Logging              │
│  • Device ID Verification    • Context Extraction           │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   POLICY ENGINE                              │
│  • RBAC Evaluation           • Location Checks              │
│  • Trust Score Assessment    • Time-based Rules             │
│  • MFA Verification          • Device Compliance            │
│  • Risk Score Calculation    • Threat Intelligence          │
└─────────────────────┬───────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
┌─────────────┐ ┌─────────────┐ ┌─────────────┐
│ HR System   │ │  Financial  │ │   Intern    │
│ (Port 8001) │ │   System    │ │   Portal    │
│             │ │ (Port 8002) │ │ (Port 8003) │
└─────────────┘ └─────────────┘ └─────────────┘
        │             │             │
        └─────────────┼─────────────┘
                      ▼
┌─────────────────────────────────────────────────────────────┐
│              MONITORING & LOGGING LAYER                      │
│  • Access Logs    • Security Events    • Audit Trail        │
└─────────────────────────────────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────────────────────────────────┐
│                   DATABASE LAYER                             │
│  • User Records    • Access Logs    • Policy History        │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔐 Core Concepts

### 1. Zero Trust Principles
- **Never Trust, Always Verify**: Every access request is authenticated and authorized
- **Least Privilege Access**: Users get minimum required permissions
- **Micro-segmentation**: Services are isolated and independently secured
- **Continuous Monitoring**: All activities are logged and analyzed

### 2. Trust Scoring
Each user has a dynamic trust score (0.0 - 1.0) based on:
- Historical behavior
- Device compliance
- Location patterns
- Authentication strength
- Recent security events

### 3. Multi-Factor Authentication (MFA)
Critical services require additional verification beyond username/password.

### 4. Context-Aware Access
Decisions consider:
- User identity and role
- Device compliance status
- Geographic location
- Time of access
- Requested action
- Service sensitivity level

---

## 📁 File Structure

```
zero-trust-Stimulator/
│
├── app.py                      # Main application entry point
├── requirements.txt            # Python dependencies
├── setup.ps1                   # Windows setup script
├── start_services.py           # Service launcher utility
├── run_tests.py               # Comprehensive test suite
├── verify_installation.py      # Installation verification
│
├── gateway/                    # API Gateway & Proxy
│   ├── __init__.py
│   ├── gateway.py             # Main gateway service
│   └── auth.py                # JWT authentication service
│
├── policy_engine/             # Access Control Engine
│   ├── __init__.py
│   ├── policy_evaluator.py    # Core policy evaluation logic
│   └── rules.py               # Policy rule definitions
│
├── services/                   # Protected Backend Services
│   ├── __init__.py
│   ├── hr_system.py           # Human Resources service
│   ├── financial_system.py    # Financial management service
│   └── intern_portal.py       # Intern resources portal
│
├── clients/                    # Client Simulation Layer
│   ├── __init__.py
│   └── client_simulator.py    # User/device simulation
│
├── database/                   # Data Persistence Layer
│   ├── __init__.py
│   ├── database.py            # Database initialization
│   └── models.py              # SQLAlchemy models
│
├── monitoring/                 # Logging & Monitoring
│   ├── __init__.py
│   └── logger.py              # Security event logger
│
└── logs/                       # Log files (auto-generated)
    ├── access.log
    ├── security.log
    ├── error.log
    └── audit.log
```

---

## 🔍 Component Details

### 1. **app.py** - Main Application
**Purpose**: Interactive CLI interface for the simulator

**Key Functions**:
- `ZeroTrustSimulator.__init__()`: Initializes simulator components
- `show_architecture()`: Displays system architecture diagram
- `show_client_profiles()`: Lists available user profiles
- `run_scenario()`: Executes single access test scenario
- `run_all_scenarios()`: Tests all predefined scenarios (granted & denied)
- `main()`: Async entry point with menu loop

**What It Does**:
1. Initializes database and logging
2. Creates client simulator and logger instances
3. Presents interactive menu with 7 options
4. Handles user input for testing different scenarios
5. Displays results with color-coded output
6. Tracks system statistics

**Menu Options**:
1. Show Architecture
2. Show Client Profiles
3. Run All Access Scenarios (13 predefined tests)
4. Run Custom Scenario (user-defined)
5. View System Statistics
6. Start All Services
7. Exit

---

### 2. **gateway/gateway.py** - API Gateway
**Purpose**: Central entry point for all service requests

**Key Components**:
- FastAPI application on port 8000
- Token validation middleware
- Request proxying to backend services
- Policy evaluation integration

**Request Flow**:
```
Client Request
    ↓
Extract JWT Token
    ↓
Validate Token
    ↓
Extract Context (device, location, IP)
    ↓
Call Policy Engine
    ↓
[ALLOW] → Forward to Service
[DENY]  → Return 403 Error
```

**Key Endpoints**:
- `GET /`: Service information
- `GET /health`: Health check
- `POST /api/proxy/{service_name}/{path:path}`: Main proxy endpoint

**What It Does**:
1. Receives all client requests
2. Extracts JWT token from Authorization header
3. Decodes token to get user identity and claims
4. Extracts context headers (X-Device-ID, X-Location)
5. Calls policy engine for access decision
6. Forwards request if allowed, denies if not
7. Logs all access attempts
8. Returns response to client

---

### 3. **gateway/auth.py** - Authentication Service
**Purpose**: JWT token generation, validation, and password hashing

**Key Functions**:

**`generate_user_token(user_id, role, trust_score, mfa_verified)`**
- Creates JWT token with user claims
- Includes: user_id, role, trust_score, MFA status, issued/expiry times
- Signs token with SECRET_KEY
- Returns encoded JWT string

**`decode_token(token)`**
- Validates JWT signature
- Checks expiration
- Returns decoded payload or raises HTTPException

**`hash_password(password)`**
- Uses bcrypt hashing algorithm
- Adds random salt for each password
- Handles 72-byte bcrypt limit
- Returns hashed password string

**`verify_password(plain_password, hashed_password)`**
- Compares plain text with bcrypt hash
- Returns True/False for match

**Security Features**:
- 24-hour token expiration
- HS256 signing algorithm
- bcrypt cost factor 12 (secure, performant)
- Safe handling of initialization errors

---

### 4. **policy_engine/policy_evaluator.py** - Policy Engine
**Purpose**: Core Zero Trust decision engine

**Policy Structure**:
Each service has a policy defining:
- `min_user_trust`: Minimum trust score required
- `max_risk_score`: Maximum acceptable risk
- `require_device_compliance`: Device check requirement
- `require_mfa`: Multi-factor auth requirement
- `allowed_roles`: RBAC roles with access
- `blocked_locations`: Denied geographic locations
- `time_restrictions`: Access time windows (optional)
- `allowed_actions`: HTTP methods permitted
- `sensitivity`: Service criticality level

**Evaluation Criteria** (8 checks):

1. **Role-Based Access Control (RBAC)**
   - Checks if user's role is in allowed_roles
   - Risk +30 if unauthorized

2. **Trust Score Check**
   - Compares user trust score vs. minimum
   - Risk +25 if below threshold

3. **MFA Verification**
   - Verifies MFA completion for sensitive services
   - Risk +20 if required but not verified

4. **Location-Based Control**
   - Blocks access from risky locations
   - Risk +35 if location blocked

5. **Time-Based Access**
   - Enforces access time windows
   - Risk +15 if outside hours

6. **Action Authorization**
   - Validates HTTP method permission
   - Risk +20 if action not allowed

7. **Device Compliance**
   - Checks device security status
   - Risk +30 if non-compliant

8. **Threat Intelligence**
   - Analyzes for malicious patterns
   - Risk +50 if threat detected

**Decision Logic**:
```python
if any_deny_reason:
    return DENY
elif risk_score > max_risk_score:
    return DENY
else:
    return ALLOW (with restrictions if needed)
```

**Key Method**:
```python
async def evaluate_access(
    user_id, role, trust_score, device_id,
    service_name, action, location, source_ip, mfa_verified
) -> Dict
```

Returns:
```json
{
    "decision": "ALLOW" | "DENY",
    "reason": "explanation",
    "risk_score": 15.5,
    "policy_evaluated": "financial_system",
    "restrictions": ["Enhanced monitoring enabled"],
    "timestamp": "2025-12-08T14:30:00.123456"
}
```

---

### 5. **policy_engine/rules.py** - Policy Rules
**Purpose**: Reusable policy rule functions

**Key Functions**:

**`check_role_authorization(user_role, allowed_roles)`**
- Simple role membership check
- Returns boolean

**`check_threat_intelligence(user_id, device_id, source_ip)`**
- Simulated threat analysis
- Checks for known malicious patterns
- Returns True if threat detected

**`calculate_risk_score(trust_score, location, device_compliance)`**
- Dynamic risk calculation
- Considers multiple factors
- Returns float 0-100

**What It Does**:
- Provides reusable policy functions
- Centralizes security logic
- Enables easy policy updates
- Supports complex rule composition

---

### 6. **services/hr_system.py** - HR Service
**Purpose**: Human Resources management service

**Port**: 8001

**Endpoints**:
- `GET /`: Service info
- `GET /api/employees`: List all employees
- `GET /api/employees/{id}`: Get employee details
- `POST /api/employees`: Create new employee
- `GET /api/payroll/{id}`: Get payroll data (sensitive)
- `GET /api/departments`: List departments
- `GET /api/performance`: Performance reviews

**Data Model**:
```python
{
    "employee_id": "emp001",
    "name": "John Doe",
    "role": "engineer",
    "department": "Engineering",
    "salary": 75000.00,
    "hire_date": "2023-01-15"
}
```

**Security Level**: High
- Requires device compliance
- Role-based access (employee, manager, finance)
- Trust score ≥ 0.7
- No MFA required

---

### 7. **services/financial_system.py** - Financial Service
**Purpose**: Financial management and accounting

**Port**: 8002

**Endpoints**:
- `GET /`: Service info
- `GET /api/transactions`: List transactions
- `GET /api/transactions/{id}`: Transaction details
- `POST /api/transactions`: Create transaction
- `GET /api/budgets`: Department budgets
- `GET /api/budgets/{dept}`: Specific budget
- `PUT /api/budgets/{dept}`: Update budget
- `GET /api/reports/financial-summary`: Summary report
- `GET /api/payroll`: Payroll information
- `GET /api/expenses`: Expense reports
- `GET /api/budget`: Overall budget

**Data Models**:
```python
# Transaction
{
    "id": "txn001",
    "date": "2024-11-20",
    "type": "payment",
    "amount": 5000.00,
    "description": "Vendor payment",
    "status": "completed"
}

# Budget
{
    "department": "Engineering",
    "allocated": 500000,
    "spent": 325000,
    "remaining": 175000
}
```

**Security Level**: Critical
- **MFA REQUIRED** (strictest security)
- Only manager and finance roles
- Trust score ≥ 0.85
- Device compliance mandatory
- Time restrictions: 6 AM - 8 PM
- Location restrictions: No public WiFi

---

### 8. **services/intern_portal.py** - Intern Portal
**Purpose**: Resources and training for interns

**Port**: 8003

**Endpoints**:
- `GET /`: Service info
- `GET /api/resources`: List learning resources
- `GET /api/resources/{id}`: Resource details
- `GET /api/training`: Training programs
- `GET /api/announcements`: Company announcements
- `GET /api/schedule`: Intern schedules

**Data Models**:
```python
# Resource
{
    "id": "res001",
    "title": "Python Basics",
    "type": "video",
    "duration": "2 hours",
    "url": "/resources/python-basics"
}

# Training
{
    "id": "train001",
    "name": "Onboarding Program",
    "duration": "2 weeks",
    "topics": ["Company culture", "Tools", "Processes"]
}
```

**Security Level**: Low
- Accessible by interns, employees, managers
- Trust score ≥ 0.5 (lowest requirement)
- Device compliance required
- No MFA required
- Read-only access (GET only)

---

### 9. **clients/client_simulator.py** - Client Simulator
**Purpose**: Simulates users and devices making requests

**Classes**:

**`ZeroTrustClient`**
- Represents single user/device
- Manages JWT token
- Makes authenticated requests

**Key Methods**:
- `__init__(user_id, role, trust_score, device_id)`: Initialize client
- `authenticate(mfa_verified)`: Get JWT token
- `request_access(service, path, method, location)`: Make request
- `_get_headers(location)`: Build request headers
- `close()`: Cleanup HTTP client

**`ClientSimulator`**
- Manages multiple client profiles
- Factory for creating clients

**Predefined Profiles**:

1. **employee_high_trust**
   - Role: employee
   - Trust: 0.9
   - Device: laptop-compliant
   - Use case: Trusted employee

2. **manager**
   - Role: manager
   - Trust: 0.95
   - Device: laptop-compliant
   - Use case: Management access

3. **intern**
   - Role: intern
   - Trust: 0.7
   - Device: mobile-compliant
   - Use case: Limited intern access

4. **employee_non_compliant**
   - Role: employee
   - Trust: 0.85
   - Device: laptop-non-compliant
   - Use case: Security policy violation

5. **suspicious**
   - Role: employee
   - Trust: 0.3
   - Device: unknown-device
   - Use case: Potential threat

**Request Flow**:
```
Create Client → Authenticate → Get Token → Make Request → Parse Response
```

---

### 10. **database/database.py** - Database Layer
**Purpose**: SQLite database initialization and management

**Functions**:

**`init_db()`**
- Creates database file (zero_trust.db)
- Initializes all tables
- Seeds default data

**`get_db()`**
- Provides database session
- Used as FastAPI dependency
- Ensures proper connection handling

**What It Does**:
1. Creates SQLite database file
2. Uses SQLAlchemy ORM for models
3. Provides async database sessions
4. Manages connection lifecycle

**Database Schema**:
- Users table
- Access logs table
- Security events table
- Policy history table

---

### 11. **database/models.py** - Data Models
**Purpose**: SQLAlchemy ORM models

**Models**:

**`User`**
```python
class User:
    id: int (primary key)
    user_id: str (unique)
    username: str
    role: str
    trust_score: float
    device_id: str
    last_login: datetime
    mfa_enabled: bool
```

**`AccessLog`**
```python
class AccessLog:
    id: int (primary key)
    timestamp: datetime
    user_id: str
    service: str
    action: str
    decision: str (ALLOW/DENY)
    risk_score: float
    reason: str
    source_ip: str
    location: str
```

**What It Does**:
- Defines database schema
- Enables ORM querying
- Provides data validation
- Manages relationships

---

### 12. **monitoring/logger.py** - Security Logger
**Purpose**: Comprehensive logging and monitoring

**Log Types**:

1. **Access Logs** (access.log)
   - All access attempts
   - Timestamps, users, services
   - Granted/denied status

2. **Security Logs** (security.log)
   - Security events
   - Failed authentications
   - Policy violations

3. **Audit Logs** (audit.log)
   - Configuration changes
   - Administrative actions
   - System events

4. **Error Logs** (error.log)
   - System errors
   - Exception traces
   - Debugging info

**Key Methods**:

**`log_access_attempt(user_id, service, decision, risk_score, reason)`**
- Records every access request
- Includes full context
- JSON formatted

**`log_security_event(event_type, severity, description, user_id)`**
- Tracks security incidents
- Categorizes by severity
- Enables threat analysis

**`get_statistics()`**
- Calculates access metrics
- Returns allow/deny rates
- Provides dashboard data

**Log Format** (JSON):
```json
{
    "timestamp": "2025-12-08T14:30:00.123456",
    "event_type": "access_attempt",
    "user_id": "manager101",
    "service": "financial_system",
    "decision": "ALLOW",
    "risk_score": 15.5,
    "reason": "All checks passed",
    "location": "office",
    "device_id": "laptop-compliant"
}
```

---

### 13. **start_services.py** - Service Launcher
**Purpose**: Convenient startup for all services

**What It Does**:
1. Starts Gateway on port 8000
2. Starts HR System on port 8001
3. Starts Financial System on port 8002
4. Starts Intern Portal on port 8003
5. Each service runs in background
6. Displays service URLs and docs

**Usage**:
```bash
python start_services.py
```

**Output**:
```
✅ All services started!

Service URLs:
  - Gateway: http://localhost:8000
  - HR System: http://localhost:8001
  - Financial System: http://localhost:8002
  - Intern Portal: http://localhost:8003

API Documentation:
  - Gateway: http://localhost:8000/docs
```

---

### 14. **run_tests.py** - Test Suite
**Purpose**: Comprehensive system testing

**Test Categories**:

1. **Import Tests**
   - Verifies all modules load
   - Checks dependencies

2. **Authentication Tests**
   - Token generation
   - Token validation
   - Password hashing

3. **Policy Engine Tests**
   - Rule evaluation
   - Access decisions
   - Risk scoring

4. **Logging Tests**
   - Log file creation
   - Event recording
   - Statistics calculation

5. **Database Tests**
   - Connection
   - Model operations
   - Data persistence

6. **Client Simulator Tests**
   - Profile creation
   - Request simulation
   - Token management

7. **Integration Tests**
   - End-to-end flows
   - Service communication
   - Error handling

**Running Tests**:
```bash
python run_tests.py
```

**Expected Output**:
```
✅ Test 1/7: Import test passed
✅ Test 2/7: Authentication test passed
✅ Test 3/7: Policy engine test passed
✅ Test 4/7: Logging test passed
✅ Test 5/7: Database test passed
✅ Test 6/7: Client simulator test passed
✅ Test 7/7: Policy rules test passed

🎉 All tests passed! (7/7)
```

---

### 15. **verify_installation.py** - Installation Checker
**Purpose**: Verifies environment setup

**What It Does**:
1. Checks Python version (≥3.8)
2. Verifies all dependencies installed
3. Tests database connectivity
4. Checks log directory creation
5. Validates service ports available
6. Tests authentication system

**Usage**:
```bash
python verify_installation.py
```

---

## 🔄 How It Works - Complete Flow

### Scenario: Manager accessing Financial System

**Step 1: Client Initialization**
```python
# Client creates instance
client = ClientSimulator().get_client("manager", mfa_verified=True)

# Client profile loaded:
{
    "user_id": "manager101",
    "role": "manager",
    "trust_score": 0.95,
    "device_id": "laptop-compliant"
}
```

**Step 2: Authentication**
```python
# Generate JWT token
token = auth.generate_user_token(
    user_id="manager101",
    role="manager",
    trust_score=0.95,
    mfa_verified=True
)

# Token payload:
{
    "user_id": "manager101",
    "role": "manager",
    "trust_score": 0.95,
    "mfa_verified": True,
    "iat": 1702048200,
    "exp": 1702134600
}
```

**Step 3: Make Request**
```python
# Client sends request
response = await client.request_access(
    service_name="financial_system",
    path="api/payroll",
    method="GET",
    location="office"
)

# Request headers:
{
    "Authorization": "Bearer eyJhbGc...",
    "X-Device-ID": "laptop-compliant",
    "X-Location": "office",
    "Content-Type": "application/json"
}
```

**Step 4: Gateway Receives Request**
```python
# Gateway extracts token
token = request.headers["Authorization"].split(" ")[1]

# Decode token
payload = auth.decode_token(token)

# Extract context
device_id = request.headers["X-Device-ID"]
location = request.headers["X-Location"]
source_ip = request.client.host
```

**Step 5: Policy Evaluation**
```python
# Call policy engine
decision = await policy_evaluator.evaluate_access(
    user_id="manager101",
    role="manager",
    trust_score=0.95,
    device_id="laptop-compliant",
    service_name="financial_system",
    action="GET",
    location="office",
    source_ip="192.168.1.100",
    mfa_verified=True
)

# Policy checks:
✅ Role check: manager in [manager, finance]
✅ Trust score: 0.95 ≥ 0.85
✅ MFA: verified (required)
✅ Device: compliant
✅ Location: office (not blocked)
✅ Time: 14:30 (within 6-20)
✅ Action: GET (allowed)
✅ Risk score: 5.0 ≤ 25.0

# Decision:
{
    "decision": "ALLOW",
    "reason": "All policy checks passed",
    "risk_score": 5.0,
    "restrictions": []
}
```

**Step 6: Forward Request**
```python
# Gateway forwards to service
response = await http_client.get(
    "http://localhost:8002/api/payroll",
    headers={"X-User-ID": "manager101"}
)

# Financial service returns:
{
    "period": "2024-11",
    "total_employees": 150,
    "total_payroll": 750000.00,
    "status": "processed"
}
```

**Step 7: Logging**
```python
# Log access attempt
logger.log_access_attempt(
    user_id="manager101",
    service="financial_system",
    action="GET /api/payroll",
    decision="ALLOW",
    risk_score=5.0,
    reason="All checks passed",
    location="office",
    device_id="laptop-compliant"
)

# Logged to: logs/access.log
```

**Step 8: Return Response**
```python
# Gateway returns to client
return {
    "success": True,
    "status_code": 200,
    "response": {
        "period": "2024-11",
        "total_payroll": 750000.00
    }
}
```

**Step 9: Display Result**
```python
# App displays to user
✅ ACCESS GRANTED
Status: 200
Response: {"period": "2024-11", "total_payroll": 750000.00}
```

---

## 🛡️ Security Policies

### Service Policy Definitions

#### HR System (hr_system)
```python
{
    "min_user_trust": 0.7,
    "max_risk_score": 40.0,
    "require_device_compliance": True,
    "require_mfa": False,
    "allowed_roles": ["employee", "manager", "finance"],
    "blocked_locations": ["high_risk_country", "suspicious"],
    "allowed_actions": ["GET", "POST"],
    "sensitivity": "high"
}
```

**Access Requirements**:
- Trust score ≥ 0.7
- Risk score ≤ 40
- Device must be compliant
- Role: employee, manager, or finance
- Location: NOT high_risk_country or suspicious
- Actions: GET, POST only
- No MFA required

---

#### Financial System (financial_system)
```python
{
    "min_user_trust": 0.85,
    "max_risk_score": 25.0,
    "require_device_compliance": True,
    "require_mfa": True,  # ⚠️ REQUIRED
    "allowed_roles": ["manager", "finance"],
    "blocked_locations": ["high_risk_country", "public_wifi", "suspicious"],
    "time_restrictions": {"start_hour": 6, "end_hour": 20},
    "allowed_actions": ["GET", "POST", "PUT"],
    "sensitivity": "critical"
}
```

**Access Requirements**:
- Trust score ≥ 0.85 (highest)
- Risk score ≤ 25 (strictest)
- Device must be compliant
- **MFA REQUIRED** (most secure)
- Role: manager or finance only
- Location: NOT high_risk_country, public_wifi, or suspicious
- Time: 6:00 AM - 8:00 PM only
- Actions: GET, POST, PUT
- Critical sensitivity

---

#### Intern Portal (intern_portal)
```python
{
    "min_user_trust": 0.5,
    "max_risk_score": 60.0,
    "require_device_compliance": True,
    "require_mfa": False,
    "allowed_roles": ["intern", "employee", "manager"],
    "blocked_locations": ["high_risk_country"],
    "allowed_actions": ["GET"],
    "sensitivity": "low"
}
```

**Access Requirements**:
- Trust score ≥ 0.5 (lowest, most permissive)
- Risk score ≤ 60
- Device must be compliant
- Role: intern, employee, or manager
- Location: NOT high_risk_country
- Actions: GET only (read-only)
- Low sensitivity
- No MFA required

---

## 📊 Access Control Matrix

### Complete Access Matrix

| Profile | HR System | Financial System | Intern Portal |
|---------|-----------|------------------|---------------|
| **employee_high_trust** | ✅ GET, POST | ❌ Not authorized | ✅ GET |
| **manager** | ✅ GET, POST | ✅ GET, POST, PUT (MFA) | ✅ GET |
| **intern** | ✅ GET, POST | ❌ Not authorized | ✅ GET |
| **employee_non_compliant** | ❌ Device issue | ❌ Device issue | ❌ Device issue |
| **suspicious** | ❌ Trust too low | ❌ Trust too low | ❌ Trust too low |

### Detailed Access Scenarios

#### ✅ GRANTED Access Scenarios (7 total)

1. **employee_high_trust → hr_system**
   - Endpoints: /api/employees, /api/departments, /api/performance
   - Methods: GET, POST
   - Locations: office, home
   - MFA: Not required
   - Reason: Role authorized, trust sufficient, device compliant

2. **employee_high_trust → intern_portal**
   - Endpoints: /api/resources, /api/training, /api/schedule
   - Methods: GET
   - Locations: office, home, public_wifi
   - MFA: Not required
   - Reason: Low security requirements, role authorized

3. **manager → hr_system**
   - Endpoints: /api/employees, /api/departments, /api/performance
   - Methods: GET, POST
   - Locations: office, home
   - MFA: Not required
   - Reason: Manager role, high trust, compliant device

4. **manager → financial_system** (⚠️ MFA REQUIRED)
   - Endpoints: /api/payroll, /api/expenses, /api/budget
   - Methods: GET, POST, PUT
   - Locations: office, home (NOT public_wifi)
   - MFA: **REQUIRED**
   - Time: 6 AM - 8 PM only
   - Reason: Manager role, high trust, MFA verified

5. **manager → intern_portal**
   - Endpoints: /api/resources, /api/training, /api/schedule
   - Methods: GET
   - Locations: office, home, public_wifi
   - MFA: Not required
   - Reason: Low security requirements

6. **intern → hr_system**
   - Endpoints: /api/employees, /api/departments, /api/performance
   - Methods: GET, POST
   - Locations: office, home
   - MFA: Not required
   - Reason: Intern role authorized, trust sufficient

7. **intern → intern_portal**
   - Endpoints: /api/resources, /api/training, /api/schedule
   - Methods: GET
   - Locations: office, home, public_wifi
   - MFA: Not required
   - Reason: Designed for intern access

---

#### ❌ DENIED Access Scenarios (6 tested)

1. **employee_high_trust → financial_system**
   - Reason: Role 'employee' not authorized (needs manager/finance)
   - Risk: +30

2. **intern → financial_system**
   - Reason: Role 'intern' not authorized + Trust too low (0.7 < 0.85)
   - Risk: +55

3. **employee_non_compliant → hr_system**
   - Reason: Device 'laptop-non-compliant' not compliant
   - Risk: +30

4. **suspicious → intern_portal**
   - Reason: Trust score 0.3 too low + Device non-compliant
   - Risk: +80

5. **manager → financial_system (no MFA)**
   - Reason: MFA required but not verified
   - Risk: +20

6. **manager → financial_system (public_wifi)**
   - Reason: Access from blocked location 'public_wifi'
   - Risk: +35

---

## 🚀 Setup and Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step-by-Step Setup

**1. Clone/Download Project**
```bash
cd "d:\uni data\zero-trust-Stimulator"
```

**2. Create Virtual Environment**
```bash
python -m venv venv
```

**3. Activate Virtual Environment**
```powershell
# Windows PowerShell
.\venv\Scripts\Activate.ps1

# Windows CMD
venv\Scripts\activate.bat

# Linux/Mac
source venv/bin/activate
```

**4. Install Dependencies**
```bash
pip install -r requirements.txt
```

**5. Verify Installation**
```bash
python verify_installation.py
```

Expected output:
```
✅ Python version: 3.11.x
✅ All dependencies installed
✅ Database initialized
✅ Log directories created
✅ Ports available
✅ Authentication working
```

**6. Initialize Database**
```bash
python -c "from database.database import init_db; init_db()"
```

---

## 📖 Usage Guide

### Starting the System

**Method 1: Using Service Launcher (Recommended)**
```bash
# Start all services at once
python start_services.py
```

**Method 2: Manual Start (for debugging)**
```bash
# Terminal 1: Gateway
python gateway/gateway.py

# Terminal 2: HR System
python services/hr_system.py

# Terminal 3: Financial System
python services/financial_system.py

# Terminal 4: Intern Portal
python services/intern_portal.py
```

**Method 3: Using Main App (services start automatically)**
```bash
python app.py
# Select option 6: Start All Services
```

---

### Using the Interactive Menu

**1. Start Application**
```bash
python app.py
```

**2. Menu Options**

```
1. Show Architecture
   - Displays system architecture diagram
   - Shows component relationships
   - Explains data flow

2. Show Client Profiles
   - Lists all 5 user profiles
   - Shows trust scores, roles, devices
   - Explains each profile's purpose

3. Run All Access Scenarios
   - Automatically tests 13 scenarios
   - 7 granted scenarios
   - 6 denied scenarios
   - Shows summary statistics

4. Run Custom Scenario
   - Choose any profile
   - Select service
   - Specify endpoint and method
   - Set location and MFA
   - See real-time decision

5. View System Statistics
   - Total requests processed
   - Allow/Deny rates
   - Success percentages

6. Start All Services
   - Launches all 4 services
   - Shows startup commands
   - Displays service URLs

7. Exit
   - Graceful shutdown
   - Saves logs
```

---

### Testing Specific Scenarios

#### Test 1: Successful Manager Access (Financial)
```bash
Profile: manager
Service: financial_system
Path: api/payroll
Method: GET
Location: office
MFA: yes

Expected: ✅ ACCESS GRANTED
```

#### Test 2: Denied Access (Wrong Role)
```bash
Profile: intern
Service: financial_system
Path: api/payroll
Method: GET
Location: office
MFA: yes

Expected: ❌ ACCESS DENIED
Reason: Role 'intern' not authorized
```

#### Test 3: Denied Access (Device Non-Compliant)
```bash
Profile: employee_non_compliant
Service: hr_system
Path: api/employees
Method: GET
Location: office
MFA: no

Expected: ❌ ACCESS DENIED
Reason: Device not compliant
```

#### Test 4: Denied Access (Missing MFA)
```bash
Profile: manager
Service: financial_system
Path: api/expenses
Method: GET
Location: office
MFA: no

Expected: ❌ ACCESS DENIED
Reason: MFA required but not verified
```

#### Test 5: Denied Access (Blocked Location)
```bash
Profile: manager
Service: financial_system
Path: api/budget
Method: GET
Location: public_wifi
MFA: yes

Expected: ❌ ACCESS DENIED
Reason: Access from blocked location
```

---

## 🧪 Testing

### Running Tests

**Full Test Suite**
```bash
python run_tests.py
```

**Individual Tests**
```python
# Test imports
python -c "from run_tests import test_imports; test_imports()"

# Test authentication
python -c "from run_tests import test_authentication; test_authentication()"

# Test policy engine
python -c "from run_tests import test_policy_engine; import asyncio; asyncio.run(test_policy_engine())"
```

### Test Coverage

**1. Unit Tests**
- Individual component testing
- Function-level validation
- Error handling checks

**2. Integration Tests**
- Component interaction
- End-to-end flows
- Service communication

**3. Security Tests**
- Authentication validation
- Authorization checks
- Token security
- Password hashing

**4. Performance Tests**
- Request throughput
- Response times
- Concurrent access

---

## 📊 Monitoring and Logs

### Log Files

**1. access.log**
- All access attempts
- Granted and denied
- Timestamps and context

**2. security.log**
- Security events
- Policy violations
- Suspicious activities

**3. error.log**
- System errors
- Exceptions
- Stack traces

**4. audit.log**
- Configuration changes
- Administrative actions
- System modifications

### Reading Logs

**View recent access logs**
```powershell
Get-Content logs\access.log -Tail 20
```

**View errors**
```powershell
Get-Content logs\error.log -Tail 20
```

**Search for specific user**
```powershell
Select-String -Path logs\access.log -Pattern "manager101"
```

**Count denied requests**
```powershell
(Select-String -Path logs\access.log -Pattern "DENY").Count
```

---

## 🎯 Key Takeaways

### Zero Trust Implementation

1. **Never Trust, Always Verify**
   - Every request is authenticated
   - Every action is authorized
   - Continuous validation

2. **Least Privilege**
   - Users get minimum permissions
   - Role-based restrictions
   - Action-level control

3. **Defense in Depth**
   - Multiple security layers
   - Gateway → Policy Engine → Services
   - Redundant checks

4. **Continuous Monitoring**
   - All activities logged
   - Real-time analysis
   - Audit trail maintained

### Security Best Practices

1. **Strong Authentication**
   - JWT tokens with expiration
   - bcrypt password hashing
   - MFA for sensitive data

2. **Context-Aware Access**
   - Device compliance checks
   - Location validation
   - Time-based restrictions

3. **Dynamic Trust**
   - Trust scores per user
   - Risk score calculation
   - Adaptive policies

4. **Comprehensive Logging**
   - Detailed access logs
   - Security event tracking
   - Audit compliance

---

## 🔧 Troubleshooting

### Common Issues

**1. Services won't start**
```bash
# Check if ports are in use
netstat -ano | findstr "8000 8001 8002 8003"

# Kill processes if needed
Stop-Process -Name "python" -Force

# Restart services
python start_services.py
```

**2. Database errors**
```bash
# Reinitialize database
python -c "from database.database import init_db; init_db()"
```

**3. Import errors**
```bash
# Verify dependencies
pip install -r requirements.txt --upgrade

# Check installation
python verify_installation.py
```

**4. Authentication failures**
```bash
# Check token generation
python -c "from gateway.auth import AuthService; print(AuthService.generate_user_token('test', 'user', 0.5, False))"
```

---

## 📚 Additional Resources

### Documentation Links
- FastAPI: https://fastapi.tiangolo.com/
- JWT: https://jwt.io/
- SQLAlchemy: https://www.sqlalchemy.org/
- NIST Zero Trust: https://www.nist.gov/publications/zero-trust-architecture

### Learning Resources
- Zero Trust Architecture principles
- OAuth 2.0 and JWT standards
- Role-Based Access Control (RBAC)
- Attribute-Based Access Control (ABAC)

---

## 📝 Summary

This Zero Trust Network Simulator demonstrates:

✅ **Comprehensive security architecture** following NIST guidelines
✅ **JWT-based authentication** with token validation
✅ **Multi-layered authorization** using RBAC and ABAC
✅ **Dynamic risk assessment** with trust scoring
✅ **Context-aware access control** considering device, location, time
✅ **Continuous monitoring** with detailed logging
✅ **Micro-segmentation** with isolated services
✅ **Defense in depth** with multiple security layers

The project provides a complete, working implementation of Zero Trust principles suitable for academic study and enterprise architecture reference.

---

**End of Documentation**

*Generated: December 8, 2025*
*Version: 1.0*
*Project: Zero Trust Network Simulator*
