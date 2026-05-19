"""Installation verification and system check"""
import sys
import subprocess
from pathlib import Path
import io

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major >= 3 and version.minor >= 9:
        print("✅ Python version is compatible (3.9+)")
        return True
    else:
        print("❌ Python 3.9 or higher required")
        return False

def check_dependencies():
    """Check if dependencies are installed"""
    print("\n📦 Checking Dependencies...")
    
    required = [
        "fastapi",
        "uvicorn",
        "pydantic",
        "jwt",
        "cryptography",
        "passlib",
        "sqlalchemy",
        "httpx"
    ]
    
    missing = []
    for package in required:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - NOT INSTALLED")
            missing.append(package)
    
    if missing:
        print(f"\n⚠️  Missing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    return True

def check_directory_structure():
    """Check if all required directories exist"""
    print("\n📁 Checking Directory Structure...")
    
    required_dirs = [
        "clients",
        "gateway",
        "policy_engine",
        "services",
        "monitoring",
        "database"
    ]
    
    all_exist = True
    for dir_name in required_dirs:
        path = Path(dir_name)
        if path.exists():
            print(f"✅ {dir_name}/")
        else:
            print(f"❌ {dir_name}/ - MISSING")
            all_exist = False
    
    return all_exist

def check_files():
    """Check if key files exist"""
    print("\n📄 Checking Key Files...")
    
    required_files = [
        "app.py",
        "requirements.txt",
        "gateway/gateway.py",
        "gateway/auth.py",
        "policy_engine/policy_evaluator.py",
        "services/hr_system.py",
        "services/financial_system.py",
        "services/intern_portal.py",
        "clients/client_simulator.py",
        "monitoring/logger.py",
        "database/models.py"
    ]
    
    all_exist = True
    for file_path in required_files:
        path = Path(file_path)
        if path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - MISSING")
            all_exist = False
    
    return all_exist

def create_logs_directory():
    """Create logs directory if it doesn't exist"""
    logs_dir = Path("logs")
    if not logs_dir.exists():
        logs_dir.mkdir()
        print("✅ Created logs/ directory")
    else:
        print("✅ logs/ directory exists")

def check_database():
    """Check if database can be initialized"""
    print("\n🗄️  Checking Database...")
    try:
        from database.database import init_db, engine
        init_db()
        print("✅ Database initialized successfully")
        
        # Check if tables were created
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        if tables:
            print(f"✅ Found {len(tables)} tables: {', '.join(tables)}")
            return True
        else:
            print("⚠️  No tables found")
            return False
    
    except Exception as e:
        print(f"❌ Database error: {e}")
        return False

def test_imports():
    """Test if all modules can be imported"""
    print("\n🔧 Testing Module Imports...")
    
    modules = [
        "gateway.auth",
        "gateway.gateway",
        "policy_engine.policy_evaluator",
        "policy_engine.rules",
        "monitoring.logger",
        "database.models",
        "clients.client_simulator"
    ]
    
    all_imported = True
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except Exception as e:
            print(f"❌ {module} - {str(e)}")
            all_imported = False
    
    return all_imported

def main():
    """Run all checks"""
    print("=" * 70)
    print("Zero Trust Network Simulator - Installation Verification")
    print("=" * 70)
    
    checks = {
        "Python Version": check_python_version(),
        "Dependencies": check_dependencies(),
        "Directory Structure": check_directory_structure(),
        "Files": check_files(),
        "Module Imports": test_imports(),
        "Database": check_database()
    }
    
    # Create logs directory
    print("\n📂 Setting up directories...")
    create_logs_directory()
    
    # Summary
    print("\n" + "=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    
    for check_name, passed in checks.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{check_name}: {status}")
    
    all_passed = all(checks.values())
    
    print("\n" + "=" * 70)
    if all_passed:
        print("🎉 All checks passed! System is ready to use.")
        print("\nNext steps:")
        print("1. Start services: python start_services.py")
        print("2. Run simulator: python app.py")
        print("3. Or read QUICKSTART.md for detailed instructions")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        print("\nCommon solutions:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Verify all files are present")
        print("3. Check Python version is 3.9+")
    print("=" * 70)

if __name__ == "__main__":
    main()
