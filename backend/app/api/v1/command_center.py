from fastapi import APIRouter

router = APIRouter()

@router.get('/ea')
def ea_command_center_status():
    return {
        "module": "EA Command Center",
        "controls": ["MIS", "EM", "EA"],
        "events": [
            "low inventory", "delayed checklist", "high laundry loss", "unresolved complaint",
            "late purchase", "room not ready", "food cost variance", "pending EA escalation",
            "owner daily MIS summary"
        ]
    }
