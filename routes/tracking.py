from fastapi import APIRouter, HTTPException, status, Body, Depends
from sqlalchemy.orm import Session
from typing import List

from database.connection import get_db
from models.tracking import OrderSent

order_sent_router = APIRouter(tags=["OrdersSent"])

@order_sent_router.get("/")
async def retrieve_all_orders_sent(db: Session = Depends(get_db)):
    orders_sent = db.query(OrderSent).all()
    return orders_sent

@order_sent_router.get("/{id}")
async def retrieve_order_sent(id: int, db: Session = Depends(get_db)):
    order = db.query(OrderSent).filter(OrderSent.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order sent with supplied ID does not exist")
    return order

@order_sent_router.post("/new")
async def create_order_sent(body: dict = Body(...), db: Session = Depends(get_db)):
    new_order_sent = OrderSent(**body)
    db.add(new_order_sent)
    db.commit()
    db.refresh(new_order_sent)
    return {"message": "Order sent created successfully"}

@order_sent_router.delete("/{id}")
async def delete_order_sent(id: int, db: Session = Depends(get_db)):
    order = db.query(OrderSent).filter(OrderSent.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order sent with supplied ID does not exist")
    db.delete(order)
    db.commit()
    return {"message": "Order sent deleted successfully"}

@order_sent_router.delete("/")
async def delete_all_orders_sent(db: Session = Depends(get_db)):
    db.query(OrderSent).delete()
    db.commit()
    return {"message": "All orders sent deleted successfully"}


@order_sent_router.put("/{id}")
async def update_order_sent(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    order = db.query(OrderSent).filter(OrderSent.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order sent with supplied ID does not exist")

    for key, value in body.items():
        setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return {"message": "Order sent updated successfully"}


@order_sent_router.post("/new")
async def create_order_sent(body: dict = Body(..., example={
    "data": "2024-01-15",
    "customer": "Иванов Иван",
    "customer_phone": "+79171234567",
    "customer_email": "ivanov@example.com",
    "point_of_departure": "Москва",
    "final_destination": "Санкт-Петербург",
    "type": "Опасный",
    "weight": 1000,
    "size": 100,
    "value": 50000,
    "status": "В пути",
    "driver_id": 1,
    "location": "Координаты"
}), db: Session = Depends(get_db)):
    valid_fields = ['data', 'customer', 'customer_phone', 'customer_email', 'point_of_departure',
                    'final_destination', 'type', 'weight', 'size', 'value', 'status', 'driver_id', 'location']

    filtered_body = {k: v for k, v in body.items() if k in valid_fields}
    new_order_sent = OrderSent(**filtered_body)
    db.add(new_order_sent)
    db.commit()
    db.refresh(new_order_sent)
    return {"message": "Order sent created successfully"}

@order_sent_router.get("/{id}/location")
async def get_order_location(id: int, db: Session = Depends(get_db)):
    order = db.query(OrderSent).filter(OrderSent.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order sent not found")
    return {
        "order_id": order.id,
        "current_location": order.location,
        "status": order.status,
        "from": order.point_of_departure,
        "to": order.final_destination
    }