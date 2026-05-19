"""
Zero Trust Network Simulator - Main Application
Comprehensive implementation following academic guidelines and best practices
"""
import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from clients.client_simulator import ClientSimulator, ZeroTrustClient
from monitoring.logger import SecurityLogger
from database.database import init_db
import json

class ZeroTrustSimulator:
    """Main Zero Trust Network Simulator"""
    
    def __init__(self):
        self.logger = SecurityLogger()
        self.client_simulator = ClientSimulator()
        print("🔐 Zero Trust Network Simulator Initialized")
        print("=" * 70)
    
    def show_architecture(self):
        """Display system architecture"""
        print("\n📐 ZERO TRUST ARCHITECTURE")
        print("=" * 70)
        print("""
        ┌─────────────┐
        │   Clients   │ (Users/Devices with JWT tokens)
        └──────┬──────┘
               │
               ▼
        ┌─────────────────────┐
        │   Gateway/Proxy     │ (Port 8000 - FastAPI)
        │  - Token validation │
        │  - Request logging  │
        └──────┬──────────────┘
               │
               ▼
        ┌─────────────────────┐
        │  Policy Engine      │
        │  - RBAC/ABAC rules  │
        │  - Trust scoring    │
        │  - Risk evaluation  │
        └──────┬──────────────┘
               │
               ▼
        ┌─────────────────────────────────────────┐
        │         Protected Services              │
        │  - HR System (8001)                     │
        │  - Financial System (8002)              │
        │  - Intern Portal (8003)                 │
        └─────────────────────────────────────────┘
               │
               ▼
        ┌─────────────────────┐
        │  Monitoring/Logs    │
        │  - Access logs      │
        │  - Security events  │
        │  - Audit trail      │
        └─────────────────────┘
        """)
    
    def show_client_profiles(self):
        """Display available client profiles"""
        print("\n👥 AVAILABLE CLIENT PROFILES")
        print("=" * 70)
        profiles = self.client_simulator.list_profiles()
        
        for name, profile in profiles.items():
            print(f"\n{name}:")
            print(f"  User ID: {profile['user_id']}")
            print(f"  Role: {profile['role']}")
            print(f"  Trust Score: {profile['trust_score']}")
            print(f"  Device: {profile['device_id']}")
            print(f"  Description: {profile['description']}")
    
    async def run_scenario(self, scenario_name: str, client_profile: str,
                          service: str, path: str, method: str = "GET",
                          location: str = "office", data: dict = None,
                          mfa_verified: bool = False):
        """Run a single test scenario"""
        print(f"\n🧪 SCENARIO: {scenario_name}")
        print("-" * 70)
        
        client = self.client_simulator.get_client(client_profile, mfa_verified=mfa_verified)
        print(f"Client: {client.user_id} ({client.role})")
        print(f"Device: {client.device_id}")
        print(f"Target: {service}/{path}")
        print(f"Location: {location}")
        print(f"Method: {method}")
        print(f"MFA Verified: {'✅ Yes' if mfa_verified else '❌ No'}")
        
        result = await client.request_access(
            service_name=service,
            path=path,
            method=method,
            location=location,
            data=data
        )
        
        if result['success']:
            print(f"✅ ACCESS GRANTED")
            print(f"Status: {result['status_code']}")
            if 'response' in result:
                print(f"Response: {json.dumps(result['response'], indent=2)[:200]}...")
        else:
            print(f"❌ ACCESS DENIED")
            print(f"Status: {result.get('status_code', 'N/A')}")
            error_detail = result.get('error', {})
            if isinstance(error_detail, dict):
                # Handle nested detail structure
                detail = error_detail.get('detail', error_detail)
                if isinstance(detail, dict):
                    print(f"Reason: {detail.get('reason', detail.get('message', 'Unknown'))}")
                else:
                    print(f"Reason: {detail}")
            else:
                print(f"Error: {error_detail}")
        
        await client.close()
        return result
    
    async def run_all_scenarios(self):
        """Run all access scenarios - both granted and denied"""
        print("\n🧪 RUNNING ALL ACCESS SCENARIOS")
        print("=" * 70)
        
        scenarios = [
            # GRANTED scenarios
            ("employee_high_trust", "hr_system", "api/employees", "GET", "office", False, "✅ GRANTED"),
            ("employee_high_trust", "intern_portal", "api/resources", "GET", "office", False, "✅ GRANTED"),
            ("manager", "hr_system", "api/departments", "GET", "office", False, "✅ GRANTED"),
            ("manager", "financial_system", "api/payroll", "GET", "office", True, "✅ GRANTED"),
            ("manager", "intern_portal", "api/training", "GET", "office", False, "✅ GRANTED"),
            ("intern", "hr_system", "api/performance", "GET", "office", False, "✅ GRANTED"),
            ("intern", "intern_portal", "api/schedule", "GET", "public_wifi", False, "✅ GRANTED"),
            
            # DENIED scenarios
            ("employee_high_trust", "financial_system", "api/payroll", "GET", "office", False, "❌ DENIED - Role not authorized"),
            ("intern", "financial_system", "api/budget", "GET", "office", True, "❌ DENIED - Role + Trust too low"),
            ("employee_non_compliant", "hr_system", "api/employees", "GET", "office", False, "❌ DENIED - Device non-compliant"),
            ("suspicious", "intern_portal", "api/resources", "GET", "office", False, "❌ DENIED - Trust too low + Device"),
            ("manager", "financial_system", "api/payroll", "GET", "public_wifi", True, "❌ DENIED - Blocked location"),
            ("manager", "financial_system", "api/payroll", "GET", "office", False, "❌ DENIED - MFA required"),
        ]
        
        granted_count = 0
        denied_count = 0
        
        for idx, (profile, service, path, method, location, mfa, expected) in enumerate(scenarios, 1):
            print(f"\n[{idx}/{len(scenarios)}] Testing: {profile} → {service}/{path}")
            print(f"Location: {location}, MFA: {mfa}, Expected: {expected}")
            print("-" * 70)
            
            try:
                result = await self.run_scenario(
                    scenario_name=f"Scenario {idx}",
                    client_profile=profile,
                    service=service,
                    path=path,
                    method=method,
                    location=location,
                    mfa_verified=mfa
                )
                
                if result['success']:
                    granted_count += 1
                else:
                    denied_count += 1
                    
            except Exception as e:
                print(f"❌ Error: {e}")
                denied_count += 1
            
            await asyncio.sleep(0.5)  # Small delay between requests
        
        print("\n" + "=" * 70)
        print("📊 SUMMARY")
        print("=" * 70)
        print(f"Total Scenarios: {len(scenarios)}")
        print(f"✅ Access Granted: {granted_count}")
        print(f"❌ Access Denied: {denied_count}")
        print("=" * 70)


def print_menu():
    """Print main menu"""
    print("\n" + "=" * 70)
    print("ZERO TRUST NETWORK SIMULATOR - MAIN MENU")
    print("=" * 70)
    print("1. Show Architecture")
    print("2. Show Client Profiles")
    print("3. Run All Access Scenarios")
    print("4. Run Custom Scenario")
    print("5. View System Statistics")
    print("6. Start All Services (separate terminals)")
    print("7. Exit")
    print("=" * 70)

async def main():
    """Main application entry point"""
    print("""
╔═══════════════════════════════════════════════════════════════════╗
║                                                                   ║
║        ZERO TRUST NETWORK SIMULATOR                               ║
║        Information Security Semester Project                      ║
║                                                                   ║
║        Following NIST Zero Trust Architecture Guidelines          ║
║        Implements: Authentication, Authorization, Policy Engine   ║
║                    Monitoring, Logging, and Access Control        ║
║                                                                   ║
╚═══════════════════════════════════════════════════════════════════╝
    """)
    
    # Initialize database
    print("Initializing database...")
    init_db()
    print("✅ Database initialized\n")
    
    simulator = ZeroTrustSimulator()
    
    print("""
⚠️  Services should be running on:
  - Gateway: http://localhost:8000
  - HR System: http://localhost:8001
  - Financial System: http://localhost:8002
  - Intern Portal: http://localhost:8003

Ready to proceed...
    """)
    
    await asyncio.sleep(2)
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == "1":
            simulator.show_architecture()
        
        elif choice == "2":
            simulator.show_client_profiles()
        
        elif choice == "3":
            await simulator.run_all_scenarios()
            input("\nPress Enter to continue...")
        
        elif choice == "4":
            print("\n📝 Custom Scenario Configuration")
            print("-" * 70)
            simulator.show_client_profiles()
            
            profile = input("\nEnter client profile name: ").strip()
            
            # Validate profile exists
            available_profiles = simulator.client_simulator.list_profiles()
            if profile not in available_profiles:
                print(f"\n❌ Error: Unknown client profile '{profile}'")
                print(f"Available profiles: {', '.join(available_profiles.keys())}")
                continue
            
            service = input("Enter service name (hr_system/financial_system/intern_portal): ").strip()
            
            # Validate service
            valid_services = ["hr_system", "financial_system", "intern_portal"]
            if service not in valid_services:
                print(f"\n❌ Error: Invalid service '{service}'")
                print(f"Valid services: {', '.join(valid_services)}")
                continue
            
            path = input("Enter API path (e.g., api/employees): ").strip()
            method = input("Enter HTTP method (GET/POST/PUT/DELETE) [GET]: ").strip() or "GET"
            location = input("Enter location (office/home/high_risk_country) [office]: ").strip() or "office"
            mfa_input = input("MFA verified? (yes/no) [no]: ").strip().lower() or "no"
            mfa_verified = mfa_input in ["yes", "y"]
            
            try:
                await simulator.run_scenario(
                    scenario_name="Custom Scenario",
                    client_profile=profile,
                    service=service,
                    path=path,
                    method=method,
                    location=location,
                    mfa_verified=mfa_verified
                )
            except Exception as e:
                print(f"\n❌ Error running scenario: {e}")
        
        elif choice == "5":
            print("\n📈 SYSTEM STATISTICS")
            print("=" * 70)
            stats = simulator.logger.get_statistics()
            print(f"Total Requests: {stats['total_requests']}")
            print(f"Allowed: {stats['allowed_requests']} ({stats['allow_rate']:.1f}%)")
            print(f"Denied: {stats['denied_requests']} ({stats['deny_rate']:.1f}%)")
        
        elif choice == "6":
            print("\n🚀 Service Startup Commands:")
            print("-" * 70)
            print("Run these in separate terminal windows:")
            print("1. python gateway/gateway.py")
            print("2. python services/hr_system.py")
            print("3. python services/financial_system.py")
            print("4. python services/intern_portal.py")
        
        elif choice == "7":
            print("\n👋 Thank you for using Zero Trust Network Simulator!")
            print("Logs saved in ./logs/ directory")
            break
        
        else:
            print("❌ Invalid choice. Please try again.")
        
        if choice != "3":  # Don't wait after running all scenarios (already has its own wait)
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Simulator terminated by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
