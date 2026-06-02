from fastapi import APIRouter
from . import system, masters, operations, command_center

router = APIRouter()
router.include_router(system.router, tags=["system"])
router.include_router(masters.router, prefix="/masters", tags=["masters"])
router.include_router(operations.router, prefix="/ops", tags=["operations"])
router.include_router(command_center.router, prefix="/command-center", tags=["command-center"])
