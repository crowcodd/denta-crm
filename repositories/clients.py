from sqlalchemy.orm import Session
from models import Patient
from datetime import datetime

def get_clients(db: Session):
    return db.query(Patient).filter(Patient.deleted_at.is_(None)).all()

def get_client(db: Session, client_id: int):
    return db.query(Patient).filter(Patient.id == client_id, Patient.deleted_at.is_(None)).first()

def create_client(db: Session, client: dict):
    db_client = Patient(**client)
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client

def update_client(db: Session, client_id: int, client: dict):
    client['updated_at'] = datetime.utcnow()
    db.query(Patient).filter(Patient.id == client_id).update(client)
    db.commit()

def delete_client(db: Session, client_id: int):
    db.query(Patient).filter(Patient.id == client_id).update({"deleted_at": datetime.utcnow()})
    db.commit()