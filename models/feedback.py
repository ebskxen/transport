from sqlalchemy import Column, Integer, String, Text
from database.connection import Base

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    date = Column(String)
    sender_id = Column(Integer)
    recipient_id = Column(Integer)
    text = Column(Text)

    example = {
        "date": "2024-01-15",
        "sender_id": 1,
        "recipient_id": 2,
        "text": "Где мой заказ?"
    }