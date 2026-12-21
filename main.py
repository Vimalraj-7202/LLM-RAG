from fastapi import FastAPI
from colorama import Fore, Style, just_fix_windows_console
from routes.askQuestion_route import router
from routes.chatHistory_route import router as history_router
from testEmbedding import test_embedding
from testParagraph import test_paragraph
from testSimilarity import test_similarity
from test_semantic import test_search
from testdocument_embedding import test_document_embedding
from test_embedded import test_embedded
from testdocument_loader import doc_loader

# from testGemini import test_connection



just_fix_windows_console()

BANNER = [
    "██╗     ██╗     ███╗   ███╗",
    "██║     ██║     ████╗ ████║",
    "██║     ██║     ██╔████╔██║",
    "██║     ██║     ██║╚██╔╝██║",
    "███████╗███████╗██║ ╚═╝ ██║",
    "╚══════╝╚══════╝╚═╝     ╚═╝",
]
BANNER_COLORS = [Fore.CYAN, Fore.CYAN, Fore.GREEN, Fore.GREEN, Fore.MAGENTA, Fore.MAGENTA]


def print_banner():
    print()
    for line, color in zip(BANNER, BANNER_COLORS):
        print(f"{Style.BRIGHT}{color}{line}{Style.RESET_ALL}")
    print(f"{Style.BRIGHT}{Fore.YELLOW}Gemini LLM API v1.0.0{Style.RESET_ALL}")
    print()


print_banner()

app = FastAPI(
    title="Gemini AI API",
    description="API for Gemini LLM integration",
    version="1.0.0"
)
app.include_router(router)
app.include_router(history_router)
@app.on_event("startup")
async def startup_event():
    # test_embedding()
    # test_paragraph()
    # test_similarity()
    # test_document_embedding()
    # test_search()
    test_embedded()
    doc_loader()






