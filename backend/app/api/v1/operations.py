from fastapi import APIRouter

router = APIRouter()

MODULES = [
    "booking engine", "ims", "purchase order", "grn", "vendor payment fifo",
    "laundry + linen", "checklist engine", "fms engine", "kitchen recipe + kitting",
    "complaints", "maintenance", "hr compliance", "owner mis", "notifications", "ai insights"
]

@router.get('/modules')
def modules():
    return {"rj_bmp": "checklist for repetitive, fms for non-routine/escalation, ims controls all inventory", "modules": MODULES}
