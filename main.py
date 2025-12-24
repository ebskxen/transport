from fastapi import FastAPI
from database.connection import create_db_and_tables
from routes import users, orders, tracking, documents, feedback

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(users.user_router, prefix="/users")
app.include_router(orders.order_router, prefix="/orders")
app.include_router(tracking.order_sent_router, prefix="/tracking")
app.include_router(documents.documents_router, prefix="/documents")
app.include_router(feedback.message_router, prefix="/messages")

@app.get("/")
async def root():
    return {"message": "Transport API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)