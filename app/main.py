from fastapi import FastAPI
from app.routers.chat_router import chat_router
from app.routers.product_router import router as product_router
from app.routers.router_board import router_board
import app.core.chat_config  

app = FastAPI(title="Main App")

app.include_router(chat_router)
app.include_router(product_router)
app.include_router(router_board)

