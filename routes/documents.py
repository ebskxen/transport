from fastapi import APIRouter, HTTPException, status, Body, Depends
from sqlalchemy.orm import Session
from typing import List

from database.connection import get_db
from models.documents import Waybill, Document

documents_router = APIRouter(tags=["Documents"])

@documents_router.get("/waybills/")
async def retrieve_all_waybills(db: Session = Depends(get_db)):
    waybills = db.query(Waybill).all()
    return waybills

@documents_router.get("/waybills/{id}")
async def retrieve_waybill(id: int, db: Session = Depends(get_db)):
    waybill = db.query(Waybill).filter(Waybill.id == id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")
    return waybill

@documents_router.post("/waybills/new")
async def create_waybill(body: dict = Body(...), db: Session = Depends(get_db)):
    new_waybill = Waybill(**body)
    db.add(new_waybill)
    db.commit()
    db.refresh(new_waybill)
    return {"message": "Waybill created successfully"}

@documents_router.delete("/waybills/{id}")
async def delete_waybill(id: int, db: Session = Depends(get_db)):
    waybill = db.query(Waybill).filter(Waybill.id == id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")
    db.delete(waybill)
    db.commit()
    return {"message": "Waybill deleted successfully"}

@documents_router.get("/documents/")
async def retrieve_all_documents(db: Session = Depends(get_db)):
    documents = db.query(Document).all()
    return documents

@documents_router.get("/documents/{id}")
async def retrieve_document(id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == id).first()
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return document

@documents_router.post("/documents/new")
async def create_document(body: dict = Body(...), db: Session = Depends(get_db)):
    new_document = Document(**body)
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return {"message": "Document created successfully"}

@documents_router.delete("/documents/{id}")
async def delete_document(id: int, db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == id).first()
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    db.delete(document)
    db.commit()
    return {"message": "Document deleted successfully"}

@documents_router.delete("/waybills/")
async def delete_all_waybills(db: Session = Depends(get_db)):
    db.query(Waybill).delete()
    db.commit()
    return {"message": "All waybills deleted successfully"}

@documents_router.delete("/documents/")
async def delete_all_documents(db: Session = Depends(get_db)):
    db.query(Document).delete()
    db.commit()
    return {"message": "All documents deleted successfully"}


@documents_router.put("/waybills/{id}")
async def update_waybill(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    waybill = db.query(Waybill).filter(Waybill.id == id).first()
    if not waybill:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Waybill not found")

    for key, value in body.items():
        setattr(waybill, key, value)

    db.commit()
    db.refresh(waybill)
    return {"message": "Waybill updated successfully"}


@documents_router.put("/documents/{id}")
async def update_document(id: int, body: dict = Body(...), db: Session = Depends(get_db)):
    document = db.query(Document).filter(Document.id == id).first()
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")

    for key, value in body.items():
        setattr(document, key, value)

    db.commit()
    db.refresh(document)
    return {"message": "Document updated successfully"}

@documents_router.post("/waybills/new")
async def create_waybill(body: dict = Body(..., example={
    "driver_id": 1,
    "file": "waybill_001.pdf"
}), db: Session = Depends(get_db)):
    valid_fields = ['driver_id', 'file']
    filtered_body = {k: v for k, v in body.items() if k in valid_fields}
    new_waybill = Waybill(**filtered_body)
    db.add(new_waybill)
    db.commit()
    db.refresh(new_waybill)
    return {"message": "Waybill created successfully"}

@documents_router.post("/documents/new")
async def create_document(body: dict = Body(..., example={
    "period": "2024-01-01 - 2024-01-31",
    "report_type": "Ежемесячный",
    "extra": "Доставленные заказы",
    "file": "report_january.pdf"
}), db: Session = Depends(get_db)):
    valid_fields = ['period', 'report_type', 'extra', 'file']
    filtered_body = {k: v for k, v in body.items() if k in valid_fields}
    new_document = Document(**filtered_body)
    db.add(new_document)
    db.commit()
    db.refresh(new_document)
    return {"message": "Document created successfully"}