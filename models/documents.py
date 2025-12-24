from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from database.connection import Base


class Waybill(Base):
    __tablename__ = "waybills"
    id = Column(Integer, primary_key=True, index=True)
    driver_id = Column(Integer)
    file = Column(String)

    example = {
        "driver_id": 1,
        "file": "waybill_001.pdf"
    }


class Document(Base):
    __tablename__ = "documents"
    id = Column(Integer, primary_key=True, index=True)
    period = Column(String)
    report_type = Column(String)
    extra = Column(String)
    file = Column(String)

    example = {
        "period": "2024-01-01 - 2024-01-31",
        "report_type": "Ежемесячный",
        "extra": "Доставленные заказы",
        "file": "report_january.pdf"
    }