from fastapi import APIRouter
from utils.askQuestion import ask_question,stream_question
from utils.structuredOutput import structured_question
from fastapi.responses import StreamingResponse

router=APIRouter()

@router.post("/askQuestion")
async def askquestion(question:str):
    return await ask_question(question)

@router.post("/streamQuestion")
async def streamquestion(question:str):
    return StreamingResponse(stream_question(question), media_type="text/plain")

@router.post("/structuredQuestion")
async def structuredQuestion(question: str):
    return await structured_question(question)