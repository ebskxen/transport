from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from pydantic_settings import BaseSettings

Base = declarative_base()


class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./app.db"

    model_config = {"env_file": ".env"}


settings = Settings()

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_db_and_tables():
    from models.users import User, Driver
    from models.orders import Order
    from models.tracking import OrderSent
    from models.documents import Waybill, Document
    from models.feedback import Message

    Base.metadata.create_all(bind=engine)
    print("✅ Все таблицы созданы успешно!")