"""Quick start script to run all services"""
import subprocess
import sys
import time
import os

def start_service(name, script, port, use_uvicorn=False):
    """Start a service in a new process"""
    print(f"Starting {name} on port {port}...")
    
    if sys.platform == "win32":
        # Windows
        if use_uvicorn:
            # Use uvicorn module syntax for gateway to avoid import issues
            cmd = f'start cmd /k "python -m uvicorn {script} --host 0.0.0.0 --port {port}"'
        else:
            cmd = f'start cmd /k "python {script}"'
        subprocess.Popen(cmd, shell=True)
    else:
        # Linux/Mac
        if use_uvicorn:
            cmd = f"python -m uvicorn {script} --host 0.0.0.0 --port {port}"
        else:
            cmd = f"python {script}"
        subprocess.Popen(cmd, shell=True, start_new_session=True)
    
    time.sleep(2)

def main():
    print("=" * 70)
    print("Zero Trust Network Simulator - Service Launcher")
    print("=" * 70)
    print()
    
    services = [
        ("Gateway", "gateway.gateway:app", 8000, True),  # Use uvicorn module syntax
        ("HR System", "services/hr_system.py", 8001, False),
        ("Financial System", "services/financial_system.py", 8002, False),
        ("Intern Portal", "services/intern_portal.py", 8003, False),
    ]
    
    print("Starting all services...")
    print()
    
    for service_info in services:
        if len(service_info) == 4:
            name, script, port, use_uvicorn = service_info
            start_service(name, script, port, use_uvicorn)
        else:
            name, script, port = service_info
            start_service(name, script, port, False)
    
    print()
    print("=" * 70)
    print("✅ All services started!")
    print("=" * 70)
    print()
    print("Service URLs:")
    print("  - Gateway: http://localhost:8000")
    print("  - HR System: http://localhost:8001")
    print("  - Financial System: http://localhost:8002")
    print("  - Intern Portal: http://localhost:8003")
    print()
    print("API Documentation:")
    print("  - Gateway: http://localhost:8000/docs")
    print("  - HR System: http://localhost:8001/docs")
    print("  - Financial System: http://localhost:8002/docs")
    print("  - Intern Portal: http://localhost:8003/docs")
    print()
    print("Now run: python app.py")
    print("=" * 70)

if __name__ == "__main__":
    main()
