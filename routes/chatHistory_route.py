from fastapi import APIRouter
from utils.chatHistory import get_user_questions,clearHistory
router=APIRouter()
@router.get("/user-questions")
async def get_questions():
    return {
        "questions": get_user_questions()
    }

@router.delete("/deleteHistory")
async def deleteHistory():
    clearHistory()
    return {
        "messgae":"Chat History deleted!"
    }