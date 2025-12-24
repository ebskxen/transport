from fastapi import APIRouter, HTTPException, status, Body, Depends
from sqlalchemy.orm import Session
from typing import List

from database.connection import get_db
from models.orders import Order

order_router = APIRouter(tags=["Orders"])


@order_router.get("/")
async def retrieve_all_orders(db: Session = Depends(get_db)):
    orders = db.query(Order).all()
    return orders

@order_router.get("/delivered")
async def retrieve_delivered_orders(db: Session = Depends(get_db)):
    try:
        delivered_orders = db.query(Order).filter(Order.status == "Доставлен").all()
        return delivered_orders
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving delivered orders: {str(e)}"
        )

@order_router.get("/cancelled")
async def retrieve_delivered_orders(db: Session = Depends(get_db)):
    try:
        delivered_orders = db.query(Order).filter(Order.status == "Отмене").all()
        return delivered_orders
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error retrieving delivered orders: {str(e)}"
        )

@order_router.get("/{id}")
async def retrieve_order(id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order with supplied ID does not exist")
    return order

@order_router.get("/{id}/status")
async def get_order_status(id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return {"order_id": order.id, "status": order.status}

@order_router.post("/new")
async def create_order(body: dict = Body(..., example={
    "date": "2024-01-15",
    "customer": "Иванов Иван",
    "customer_phone": "+79171234567",
    "customer_email": "ivanov@example.com",
    "point_of_departure": "Москва",
    "final_destination": "Санкт-Петербург",
    "cargo_type": "Опасный",
    "weight": 1000,
    "size": 100,
    "value": 50000,
    "status": "В обработке",
    "driver_id": 1
}), db: Session = Depends(get_db)):
    valid_fields = ['date', 'customer', 'customer_phone', 'customer_email', 'point_of_departure',
                    'final_destination', 'cargo_type', 'weight', 'size', 'value', 'status', 'driver_id']

    filtered_body = {k: v for k, v in body.items() if k in valid_fields}
    new_order = Order(**filtered_body)
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return {"message": "Order created successfully"}



@order_router.delete("/{id}")
async def delete_order(id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order with supplied ID does not exist")
    db.delete(order)
    db.commit()
    return {"message": "Order deleted successfully"}


@order_router.delete("/")
async def delete_all_orders(db: Session = Depends(get_db)):
    db.query(Order).delete()
    db.commit()
    return {"message": "All orders deleted successfully"}


@order_router.put("/{id}")
async def update_order(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order with supplied ID does not exist")

    for key, value in body.items():
        if hasattr(order, key):
            setattr(order, key, value)

    db.commit()
    db.refresh(order)
    return {"message": "Order updated successfully"}