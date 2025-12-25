from sqlalchemy.orm import Session
from models import Service
from datetime import datetime

def get_services(db: Session):
    return db.query(Service).filter(Service.deleted_at.is_(None)).all()

def get_service(db: Session, service_id: int):
    return db.query(Service).filter(Service.id == service_id, Service.deleted_at.is_(None)).first()

def create_service(db: Session, service: dict):
    db_service = Service(**service)
    db.add(db_service)
    db.commit()
    db.refresh(db_service)
    return db_service

def update_service(db: Session, service_id: int, service: dict):
    service['updated_at'] = datetime.utcnow()
    db.query(Service).filter(Service.id == service_id).update(service)
    db.commit()

def delete_service(db: Session, service_id: int):
    db.query(Service).filter(Service.id == service_id).update({"deleted_at": datetime.utcnow()})
    db.commit()