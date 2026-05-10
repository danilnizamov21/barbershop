from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_route():
    return 1

@router.post("/post")
def create_booking()