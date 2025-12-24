from sqlalchemy import Column, Integer, String
from database.connection import Base


class OrderSent(Base):
    __tablename__ = "orders_sent"
    id = Column(Integer, primary_key=True, index=True)
    data = Column(String)
    customer = Column(String)
    customer_phone = Column(String)
    customer_email = Column(String)
    point_of_departure = Column(String)
    final_destination = Column(String)
    type = Column(String)
    weight = Column(Integer)
    size = Column(Integer)
    value = Column(Integer)
    status = Column(String)
    driver_id = Column(Integer)
    location = Column(String)

    example = {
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
    }