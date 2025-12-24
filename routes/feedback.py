from fastapi import APIRouter, HTTPException, status, Body, Depends
from sqlalchemy.orm import Session
from typing import List

from database.connection import get_db
from models.feedback import Message

message_router = APIRouter(tags=["Messages"])

@message_router.get("/")
async def retrieve_all_messages(db: Session = Depends(get_db)):
    messages = db.query(Message).all()
    return messages

@message_router.get("/{id}")
async def retrieve_message(id: int, db: Session = Depends(get_db)):
    message = db.query(Message).filter(Message.id == id).first()
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message with supplied ID does not exist")
    return message

@message_router.post("/new")
async def create_message(body: dict = Body(...), db: Session = Depends(get_db)):
    new_message = Message(**body)
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    return {"message": "Message created successfully"}

@message_router.delete("/{id}")
async def delete_message(id: int, db: Session = Depends(get_db)):
    message = db.query(Message).filter(Message.id == id).first()
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message with supplied ID does not exist")
    db.delete(message)
    db.commit()
    return {"message": "Message deleted successfully"}

@message_router.delete("/")
async def delete_all_messages(db: Session = Depends(get_db)):
    db.query(Message).delete()
    db.commit()
    return {"message": "All messages deleted successfully"}

@message_router.put("/{id}")
async def update_message(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    message = db.query(Message).filter(Message.id == id).first()
    if not message:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Message with supplied ID does not exist")

    for key, value in body.items():
        setattr(message, key, value)

    db.commit()
    db.refresh(message)
    return {"message": "Message updated successfully"}

@message_router.post("/new")
async def create_message(body: dict = Body(..., example={
    "date": "2024-01-15",
    "sender_id": 1,
    "recipient_id": 2,
    "text": "Где мой заказ?"
}), db: Session = Depends(get_db)):
    valid_fields = ['date', 'sender_id', 'recipient_id', 'text']
    filtered_body = {k: v for k, v in body.items() if k in valid_fields}
    new_message = Message(**filtered_body)
    db.add(new_message)
    db.commit()
    db.refresh(new_message)
    return {"message": "Message created successfully"}