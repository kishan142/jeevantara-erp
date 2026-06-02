from fastapi import APIRouter

router = APIRouter()

@router.get('/departments')
def list_departments():
    return {"module": "department master", "status": "scaffolded"}

@router.get('/employees')
def list_employees():
    return {"module": "employee master", "status": "scaffolded"}

@router.get('/rooms')
def list_rooms():
    return {"module": "room master", "status": "scaffolded"}

@router.get('/guests')
def list_guests():
    return {"module": "guest master", "status": "scaffolded"}
