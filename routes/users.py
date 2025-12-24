from fastapi import APIRouter, HTTPException, status, Body, Depends
from sqlalchemy.orm import Session
from typing import List
import json

from database.connection import get_db
from models.users import User, Driver, UserSignIn

user_router = APIRouter(tags=["User"])

@user_router.post("/signup")
async def sign_new_user(data: dict = Body(...), db: Session = Depends(get_db)):
    user_exist = db.query(User).filter(User.email == data.get("email")).first()
    if user_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with supplied email already exists")
    new_user = User(
        email=data.get("email"),
        password=data.get("password"),
        username=data.get("username"),
        phone=data.get("phone"),
        orders=json.dumps(data.get("orders", [])),
        role=data.get("role", "Клиент")
    )
    db.add(new_user)
    db.commit()
    return {"message": "User successfully registered!"}

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn, db: Session = Depends(get_db)):
    user_exist = db.query(User).filter(User.email == user.email).first()
    if not user_exist:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User does not exist")
    if user_exist.password != user.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Wrong credentials passed")
    return {"message": "User signed in successfully"}

@user_router.get("/")
async def get_all_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return [{"id": u.id, "email": u.email, "username": u.username, "phone": u.phone, "orders": json.loads(u.orders), "role": u.role} for u in users]

@user_router.get("/{id}")
async def get_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return {"id": user.id, "email": user.email, "username": user.username, "phone": user.phone, "orders": json.loads(user.orders), "role": user.role}

@user_router.delete("/{id}")
async def delete_user(id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

@user_router.post("/drivers/signup")
async def sign_new_driver(data: dict = Body(...), db: Session = Depends(get_db)):
    driver_exist = db.query(Driver).filter(Driver.email == data.get("email")).first()
    if driver_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Driver with supplied email already exists")
    new_driver = Driver(
        email=data.get("email"),
        password=data.get("password"),
        username=data.get("username"),
        phone=data.get("phone"),
        orders_sent=json.dumps(data.get("orders_sent", [])),
        car=data.get("car")
    )
    db.add(new_driver)
    db.commit()
    return {"message": "Driver successfully registered!"}

@user_router.post("/drivers/signin")
async def sign_driver_in(data: UserSignIn, db: Session = Depends(get_db)):
    driver_exist = db.query(Driver).filter(Driver.email == data.email).first()
    if not driver_exist:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Driver does not exist")
    if driver_exist.password != data.password:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Wrong credentials passed")
    return {"message": "Driver signed in successfully"}

@user_router.get("/drivers/")
async def get_all_drivers(db: Session = Depends(get_db)):
    drivers = db.query(Driver).all()
    return [{"id": d.id, "email": d.email, "username": d.username, "phone": d.phone, "orders_sent": json.loads(d.orders_sent), "car": d.car} for d in drivers]

@user_router.get("/drivers/{id}")
async def get_driver(id: int, db: Session = Depends(get_db)):
    driver = db.query(Driver).filter(Driver.id == id).first()
    if not driver:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Driver not found")
    return {"id": driver.id, "email": driver.email, "username": driver.username, "phone": driver.phone, "orders_sent": json.loads(driver.orders_sent), "car": driver.car}

@user_router.delete("/drivers/{id}")
async def delete_driver(id: int, db: Session = Depends(get_db)):
    driver = db.query(Driver).filter(Driver.id == id).first()
    if not driver:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Driver not found")
    db.delete(driver)
    db.commit()
    return {"message": "Driver deleted successfully"}


@user_router.put("/{id}")
async def update_user(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    for key, value in body.items():
        if key == "orders":
            setattr(user, key, json.dumps(value))
        else:
            setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return {"message": "User updated successfully"}


@user_router.put("/drivers/{id}")
async def update_driver(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    driver = db.query(Driver).filter(Driver.id == id).first()
    if not driver:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Driver not found")

    for key, value in body.items():
        if key == "orders_sent":
            setattr(driver, key, json.dumps(value))
        else:
            setattr(driver, key, value)

    db.commit()
    db.refresh(driver)
    return {"message": "Driver updated successfully"}


@user_router.post("/signup")
async def sign_new_user(data: dict = Body(..., example={
    "email": "user@example.com",
    "password": "password123",
    "username": "John Doe",
    "phone": "+1234567890",
    "orders": [],
    "role": "Клиент"
}), db: Session = Depends(get_db)):
    user_exist = db.query(User).filter(User.email == data.get("email")).first()
    if user_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with supplied email already exists")

    valid_fields = ['email', 'password', 'username', 'phone', 'orders', 'role']
    filtered_data = {k: v for k, v in data.items() if k in valid_fields}

    new_user = User(
        email=filtered_data.get("email"),
        password=filtered_data.get("password"),
        username=filtered_data.get("username"),
        phone=filtered_data.get("phone"),
        orders=json.dumps(filtered_data.get("orders", [])),
        role=filtered_data.get("role", "Клиент")
    )
    db.add(new_user)
    db.commit()
    return {"message": "User successfully registered!"}


@user_router.post("/drivers/signup")
async def sign_new_driver(data: dict = Body(..., example={
    "email": "driver@example.com",
    "password": "password123",
    "username": "Driver Name",
    "phone": "+1234567890",
    "orders_sent": [],
    "car": "ABC123"
}), db: Session = Depends(get_db)):
    driver_exist = db.query(Driver).filter(Driver.email == data.get("email")).first()
    if driver_exist:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Driver with supplied email already exists")

    valid_fields = ['email', 'password', 'username', 'phone', 'orders_sent', 'car']
    filtered_data = {k: v for k, v in data.items() if k in valid_fields}

    new_driver = Driver(
        email=filtered_data.get("email"),
        password=filtered_data.get("password"),
        username=filtered_data.get("username"),
        phone=filtered_data.get("phone"),
        orders_sent=json.dumps(filtered_data.get("orders_sent", [])),
        car=filtered_data.get("car")
    )
    db.add(new_driver)
    db.commit()
    return {"message": "Driver successfully registered!"}