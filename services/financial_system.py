"""Financial System - Protected Service Example"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime, timedelta
import random

app = FastAPI(title="Financial System", version="1.0.0")

# Simulated financial data
transactions = [
    {
        "id": "txn001",
        "date": "2024-11-20",
        "type": "payment",
        "amount": 5000.00,
        "description": "Vendor payment",
        "status": "completed"
    },
    {
        "id": "txn002",
        "date": "2024-11-22",
        "type": "invoice",
        "amount": 15000.00,
        "description": "Client invoice",
        "status": "pending"
    }
]

budgets = {
    "Engineering": {"allocated": 500000, "spent": 325000, "remaining": 175000},
    "HR": {"allocated": 200000, "spent": 150000, "remaining": 50000},
    "Finance": {"allocated": 150000, "spent": 100000, "remaining": 50000}
}

@app.get("/")
async def root():
    """Service info"""
    return {
        "service": "Financial System",
        "status": "operational",
        "description": "Financial Management and Accounting System",
        "sensitivity": "critical"
    }

@app.get("/api/transactions")
async def list_transactions(limit: int = 10):
    """List recent transactions"""
    return {
        "transactions": transactions[:limit],
        "total": len(transactions)
    }

@app.get("/api/transactions/{transaction_id}")
async def get_transaction(transaction_id: str):
    """Get transaction details"""
    txn = next((t for t in transactions if t["id"] == transaction_id), None)
    if not txn:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return txn

@app.post("/api/transactions")
async def create_transaction(transaction: dict):
    """Create new transaction"""
    transaction_id = f"txn{len(transactions)+1:03d}"
    new_txn = {
        "id": transaction_id,
        "date": datetime.utcnow().isoformat(),
        "status": "pending",
        **transaction
    }
    transactions.append(new_txn)
    return {
        "message": "Transaction created",
        "transaction_id": transaction_id
    }

@app.get("/api/budgets")
async def list_budgets():
    """List department budgets"""
    return budgets

@app.get("/api/budgets/{department}")
async def get_budget(department: str):
    """Get department budget details"""
    if department not in budgets:
        raise HTTPException(status_code=404, detail="Department not found")
    return {
        "department": department,
        **budgets[department]
    }

@app.put("/api/budgets/{department}")
async def update_budget(department: str, budget: dict):
    """Update department budget"""
    if department not in budgets:
        raise HTTPException(status_code=404, detail="Department not found")
    
    budgets[department].update(budget)
    return {
        "message": "Budget updated",
        "department": department,
        "budget": budgets[department]
    }

@app.get("/api/reports/financial-summary")
async def financial_summary():
    """Get financial summary report"""
    total_budget = sum(b["allocated"] for b in budgets.values())
    total_spent = sum(b["spent"] for b in budgets.values())
    
    return {
        "period": "2024-Q4",
        "total_budget": total_budget,
        "total_spent": total_spent,
        "remaining": total_budget - total_spent,
        "utilization_rate": (total_spent / total_budget * 100) if total_budget > 0 else 0,
        "departments": budgets
    }

@app.get("/api/payroll")
async def get_payroll():
    """Get payroll information"""
    return {
        "period": "2024-11",
        "total_employees": 150,
        "total_payroll": 750000.00,
        "status": "processed",
        "payment_date": "2024-11-30"
    }

@app.get("/api/expenses")
async def get_expenses():
    """Get expense reports"""
    return {
        "total_expenses": 125000.00,
        "pending_approval": 15,
        "approved": 45,
        "categories": {
            "travel": 45000.00,
            "supplies": 30000.00,
            "equipment": 50000.00
        }
    }

@app.get("/api/budget")
async def get_budget_summary():
    """Get overall budget summary"""
    return {
        "fiscal_year": "2024",
        "total_budget": sum(b["allocated"] for b in budgets.values()),
        "departments": budgets
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
