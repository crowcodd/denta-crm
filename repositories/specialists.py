from sqlalchemy.orm import Session
from models import Specialist
from datetime import datetime

def get_specialists(db: Session):
    return db.query(Specialist).filter(Specialist.deleted_at.is_(None)).all()

def get_specialist(db: Session, specialist_id: int):
    return db.query(Specialist).filter(Specialist.id == specialist_id, Specialist.deleted_at.is_(None)).first()

def create_specialist(db: Session, specialist: dict):
    db_specialist = Specialist(**specialist)
    db.add(db_specialist)
    db.commit()
    db.refresh(db_specialist)
    return db_specialist

def update_specialist(db: Session, specialist_id: int, specialist: dict):
    specialist['updated_at'] = datetime.utcnow()
    db.query(Specialist).filter(Specialist.id == specialist_id).update(specialist)
    db.commit()

def delete_specialist(db: Session, specialist_id: int):
    db.query(Specialist).filter(Specialist.id == specialist_id).update({"deleted_at": datetime.utcnow()})
    db.commit()