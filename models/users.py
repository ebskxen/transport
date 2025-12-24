from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from database.connection import Base
from pydantic import BaseModel


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    username = Column(String)
    phone = Column(String)
    orders = Column(Text, default="[]")
    role = Column(String, default="Клиент")

    example = {
        "email": "user@example.com",
        "password": "password123",
        "username": "John Doe",
        "phone": "+1234567890",
        "orders": [],
        "role": "Клиент"
    }


class Driver(Base):
    __tablename__ = "drivers"
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    username = Column(String)
    phone = Column(String)
    orders_sent = Column(Text, default="[]")
    car = Column(String)

    example = {
        "email": "driver@example.com",
        "password": "password123",
        "username": "Driver Name",
        "phone": "+1234567890",
        "orders_sent": [],
        "car": "ABC123"
    }


class UserSignIn(BaseModel):
    email: str
    password: str

    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "user@example.com",
                "password": "password123"
            }
        }
    }
