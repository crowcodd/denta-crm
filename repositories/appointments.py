from sqlalchemy.orm import Session
from models import Appointment
from datetime import datetime

def get_appointments(db: Session):
    return db.query(Appointment).filter(Appointment.deleted_at.is_(None)).all()

def get_appointment(db: Session, appointment_id: int):
    return db.query(Appointment).filter(Appointment.id == appointment_id, Appointment.deleted_at.is_(None)).first()

def get_appointments_by_date(db: Session, date: str):
    return db.query(Appointment).filter(Appointment.date == date, Appointment.deleted_at.is_(None)).all()

def get_appointments_by_date_and_specialist(db: Session, date: str, specialist_id: int):
    return db.query(Appointment).filter(Appointment.date == date, Appointment.specialist_id == specialist_id, Appointment.deleted_at.is_(None)).all()

def get_appointments_by_date_time(db: Session, date: str, time: str):
    return db.query(Appointment).filter(Appointment.date == date, Appointment.time == time, Appointment.deleted_at.is_(None)).all()

def create_appointment(db: Session, appointment: dict):
    db_appointment = Appointment(**appointment)
    db.add(db_appointment)
    db.commit()
    db.refresh(db_appointment)
    return db_appointment

def update_appointment(db: Session, appointment_id: int, appointment: dict):
    appointment['updated_at'] = datetime.utcnow()
    db.query(Appointment).filter(Appointment.id == appointment_id).update(appointment)
    db.commit()

def delete_appointment(db: Session, appointment_id: int):
    db.query(Appointment).filter(Appointment.id == appointment_id).update({"deleted_at": datetime.utcnow()})
    db.commit()