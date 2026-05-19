"""Intern Portal - Protected Service Example"""
from fastapi import FastAPI, HTTPException
from datetime import datetime
from typing import List

app = FastAPI(title="Intern Portal", version="1.0.0")

# Simulated intern resources
resources = [
    {
        "id": "res001",
        "title": "Company Handbook",
        "type": "document",
        "description": "Employee handbook and policies",
        "url": "/documents/handbook.pdf"
    },
    {
        "id": "res002",
        "title": "Onboarding Checklist",
        "type": "document",
        "description": "New employee onboarding tasks",
        "url": "/documents/onboarding.pdf"
    },
    {
        "id": "res003",
        "title": "Training Videos",
        "type": "video",
        "description": "Introduction to company systems",
        "url": "/media/training"
    }
]

training_modules = [
    {
        "id": "trn001",
        "title": "Security Awareness",
        "duration": "30 minutes",
        "required": True,
        "completed": False
    },
    {
        "id": "trn002",
        "title": "Company Culture",
        "duration": "20 minutes",
        "required": True,
        "completed": False
    },
    {
        "id": "trn003",
        "title": "Technical Skills",
        "duration": "60 minutes",
        "required": False,
        "completed": False
    }
]

@app.get("/")
async def root():
    """Service info"""
    return {
        "service": "Intern Portal",
        "status": "operational",
        "description": "Resources and training for interns",
        "sensitivity": "low"
    }

@app.get("/api/resources")
async def list_resources():
    """List available resources"""
    return {
        "resources": resources,
        "total": len(resources)
    }

@app.get("/api/resources/{resource_id}")
async def get_resource(resource_id: str):
    """Get resource details"""
    resource = next((r for r in resources if r["id"] == resource_id), None)
    if not resource:
        raise HTTPException(status_code=404, detail="Resource not found")
    return resource

@app.get("/api/training")
async def list_training():
    """List training modules"""
    return {
        "modules": training_modules,
        "total": len(training_modules),
        "completed": sum(1 for m in training_modules if m["completed"]),
        "required": sum(1 for m in training_modules if m["required"])
    }

@app.get("/api/announcements")
async def get_announcements():
    """Get recent announcements"""
    return {
        "announcements": [
            {
                "id": "ann001",
                "title": "Welcome New Interns!",
                "date": "2024-11-01",
                "content": "Welcome to the team!"
            },
            {
                "id": "ann002",
                "title": "Holiday Schedule",
                "date": "2024-11-15",
                "content": "Office closure dates for upcoming holidays"
            }
        ]
    }

@app.get("/api/schedule")
async def get_schedule():
    """Get intern schedule"""
    return {
        "week": "2024-W48",
        "schedule": [
            {"day": "Monday", "activity": "Team meeting", "time": "10:00 AM"},
            {"day": "Wednesday", "activity": "Training session", "time": "2:00 PM"},
            {"day": "Friday", "activity": "Weekly review", "time": "4:00 PM"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8003)
