"""HR System - Protected Service Example"""
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="HR System", version="1.0.0")

# Simulated HR data
employee_data = {
    "employee245": {
        "id": "employee245",
        "name": "Vivek Shasi",
        "department": "Engineering",
        "position": "Senior Developer",
        "salary": 85000,
        "hire_date": "2020-03-15",
        "manager": "manager101"
    },
    "employee123": {
        "id": "employee123",
        "name": "John Doe",
        "department": "Engineering",
        "position": "Developer",
        "salary": 75000,
        "hire_date": "2021-06-01",
        "manager": "manager101"
    },
    "intern001": {
        "id": "intern001",
        "name": "Rahul",
        "department": "HR",
        "position": "Intern",
        "salary": 30000,
        "hire_date": "2024-01-10",
        "manager": "manager101"
    }
}

class EmployeeResponse(BaseModel):
    id: str
    name: str
    department: str
    position: str
    hire_date: str

@app.get("/")
async def root():
    """Service info"""
    return {
        "service": "HR System",
        "status": "operational",
        "description": "Human Resources Management Portal",
        "sensitivity": "high"
    }

@app.get("/api/employees", response_model=List[EmployeeResponse])
async def list_employees():
    """List all employees (basic info only)"""
    return [
        {
            "id": emp["id"],
            "name": emp["name"],
            "department": emp["department"],
            "position": emp["position"],
            "hire_date": emp["hire_date"]
        }
        for emp in employee_data.values()
    ]

@app.get("/api/employees/{employee_id}")
async def get_employee(employee_id: str):
    """Get employee details"""
    if employee_id not in employee_data:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    return employee_data[employee_id]

@app.post("/api/employees")
async def create_employee(employee: dict):
    """Create new employee record"""
    employee_id = employee.get("id")
    if not employee_id:
        raise HTTPException(status_code=400, detail="Employee ID required")
    
    if employee_id in employee_data:
        raise HTTPException(status_code=409, detail="Employee already exists")
    
    employee_data[employee_id] = {
        **employee,
        "created_at": datetime.utcnow().isoformat()
    }
    
    return {
        "message": "Employee created successfully",
        "employee_id": employee_id
    }

@app.get("/api/payroll/{employee_id}")
async def get_payroll(employee_id: str):
    """Get employee payroll information (sensitive)"""
    if employee_id not in employee_data:
        raise HTTPException(status_code=404, detail="Employee not found")
    
    emp = employee_data[employee_id]
    return {
        "employee_id": employee_id,
        "name": emp["name"],
        "salary": emp["salary"],
        "last_payment": "2024-11-15",
        "next_payment": "2024-12-15"
    }

@app.get("/api/departments")
async def get_departments():
    """Get all departments"""
    return {
        "departments": [
            {"id": "eng", "name": "Engineering", "employees": 45},
            {"id": "hr", "name": "Human Resources", "employees": 12},
            {"id": "fin", "name": "Finance", "employees": 18},
            {"id": "sales", "name": "Sales", "employees": 30}
        ]
    }

@app.get("/api/performance")
async def get_performance_reviews():
    """Get performance review data"""
    return {
        "review_cycle": "2024-Q4",
        "total_reviews": 150,
        "completed": 120,
        "pending": 30,
        "average_rating": 4.2
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
