# Zero Trust Network Simulator

A comprehensive implementation of Zero Trust security principles following NIST guidelines. This simulator demonstrates how modern organizations implement "Never Trust, Always Verify" architecture with continuous authentication, authorization, and monitoring.

## 📋 Features

- **JWT-based Authentication**: Secure token-based authentication system
- **Role-Based Access Control (RBAC)**: Hierarchical role management
- **Attribute-Based Access Control (ABAC)**: Dynamic policy evaluation
- **Trust Scoring**: Continuous risk assessment with dynamic scoring
- **Policy Engine**: Sophisticated rule evaluation system with multiple evaluation strategies
- **Real-time Monitoring**: Comprehensive logging and auditing
- **Multi-layered Security**: Defense in depth approach with multiple security layers
- **Multi-Service Architecture**: Simulates HR System, Financial System, and Intern Portal

## 🛠️ Tech Stack

- **Backend Framework**: FastAPI with async/await support
- **Authentication**: JWT (JSON Web Tokens) with PyJWT
- **Password Hashing**: bcrypt via passlib
- **Database**: SQLite with SQLAlchemy ORM
- **HTTP Client**: httpx for async requests
- **Server**: Uvicorn (ASGI)
- **Validation**: Pydantic

## 📁 Project Structure

```
zero-trust-simulator/
├── app.py                          # Main FastAPI application
├── requirements.txt                # Python dependencies
├── run_tests.py                    # Test runner script
├── setup.ps1                       # Setup script for Windows
├── start_services.py               # Service startup script
├── verify_installation.py          # Installation verification
│
├── gateway/                        # API Gateway & Authentication
│   ├── gateway.py                  # Main gateway server
│   ├── auth.py                     # Authentication logic
│   └── __init__.py
│
├── policy_engine/                  # Zero Trust Policy Engine
│   ├── policy_evaluator.py         # Policy evaluation logic
│   ├── rules.py                    # Security rules
│   └── __init__.py
│
├── database/                       # Data Layer
│   ├── database.py                 # Database configuration & queries
│   ├── models.py                   # SQLAlchemy models
│   └── __init__.py
│
├── services/                       # Protected Services
│   ├── hr_system.py                # HR Service
│   ├── financial_system.py         # Financial Service
│   ├── intern_portal.py            # Intern Portal Service
│   └── __init__.py
│
├── clients/                        # Test Clients
│   ├── client_simulator.py         # Client simulation
│   └── __init__.py
│
├── monitoring/                     # Logging & Monitoring
│   ├── logger.py                   # Logging configuration
│   └── __init__.py
│
├── logs/                           # Log files directory
├── .env.example                    # Environment variables template
├── .gitignore                      # Git ignore rules
└── PROJECT_DOCUMENTATION.md        # Detailed documentation
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/zero-trust-simulator.git
   cd zero-trust-simulator
   ```

2. **Create and activate a virtual environment**
   ```bash
   # Windows
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   
   # Linux/macOS
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Verify installation**
   ```bash
   python verify_installation.py
   ```

### Running the Application

**Windows (PowerShell):**
```powershell
.\setup.ps1
python start_services.py
```

**Linux/macOS:**
```bash
python start_services.py
```

This will start:
- **Gateway Server**: http://localhost:8000 (Authentication & Authorization)
- **HR System**: http://localhost:8001
- **Financial System**: http://localhost:8002
- **Intern Portal**: http://localhost:8003

## 📖 Usage Guide

### API Endpoints

#### Authentication (Gateway - Port 8000)
```bash
# Register a new user
POST /register
{
  "username": "john_doe",
  "password": "secure_password",
  "email": "john@example.com"
}

# Login
POST /login
{
  "username": "john_doe",
  "password": "secure_password"
}

# Request access to a service
POST /request-access
{
  "service": "financial_system",
  "resource": "/accounts"
}
```

#### Protected Services
Each service enforces Zero Trust policies:
```bash
# Access HR records
GET /hr/employee/{employee_id}
Headers: Authorization: Bearer {jwt_token}

# Access Financial data
GET /financial/accounts
Headers: Authorization: Bearer {jwt_token}

# Intern Portal access
GET /intern/dashboard
Headers: Authorization: Bearer {jwt_token}
```

### Test the System

Run automated tests:
```bash
python run_tests.py
```

Simulate client access:
```bash
python -c "from clients.client_simulator import simulate_user_access; simulate_user_access()"
```

## 🔐 Security Features Explained

### Trust Scoring System
- Dynamically calculates user trust (0.0 - 1.0)
- Factors: login history, location consistency, device compliance, MFA status
- Higher score = lower access friction
- Used for risk-based access control

### RBAC Levels
1. **Admin**: Full system access
2. **Manager**: HR and team access
3. **Employee**: Personal and team data
4. **Intern**: Limited portal access

### ABAC Rules
- Time-based access (business hours only)
- Location-based access (office IP ranges)
- Device compliance checks
- MFA requirements
- Risk score thresholds

## 📊 Monitoring & Logging

All access requests are logged with:
- User identity
- Timestamp
- Resource accessed
- Decision (allowed/denied)
- Trust score at time of access
- Risk assessment details

View logs in the `logs/` directory.

## 🧪 Testing

The project includes comprehensive tests for:
- Authentication mechanisms
- Policy evaluation
- Access control decisions
- Database operations
- Service integrations

```bash
# Run all tests
python run_tests.py

# Run specific test file
python -m pytest tests/test_auth.py -v
```

## 📚 Documentation

For detailed information about:
- Architecture and design patterns
- Security policies and rules
- Access control matrix
- Component interactions
- Advanced configuration

See [PROJECT_DOCUMENTATION.md](PROJECT_DOCUMENTATION.md)

## 🤝 Contributing

Contributions are welcome! Please ensure:
1. Code follows PEP 8 style guidelines
2. All tests pass
3. New features include tests
4. Documentation is updated

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Author

Created as an Information Security Final Project demonstrating Zero Trust Network principles.

## ⚠️ Disclaimer

This is an educational simulator for learning Zero Trust principles. It is not intended for production use. For production systems, use established security frameworks and consult with security professionals.

---

## Quick Links

- [Full Documentation](PROJECT_DOCUMENTATION.md)
- [Setup Instructions](setup.ps1)
- [Requirements](requirements.txt)
- [Environment Example](.env.example)

---

**Last Updated**: 2026-05-19
