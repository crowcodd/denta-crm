from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from models import SpecialistSchedule


def get_schedules_for_specialist(db: Session, specialist_id: int) -> List[SpecialistSchedule]:
    return (
        db.query(SpecialistSchedule)
        .filter(
            SpecialistSchedule.specialist_id == specialist_id,
            SpecialistSchedule.deleted_at.is_(None),
        )
        .order_by(SpecialistSchedule.date, SpecialistSchedule.start_time)
        .all()
    )


def get_schedules_for_specialist_and_date(
    db: Session, specialist_id: int, date: str
) -> List[SpecialistSchedule]:
    return (
        db.query(SpecialistSchedule)
        .filter(
            SpecialistSchedule.specialist_id == specialist_id,
            SpecialistSchedule.date == date,
            SpecialistSchedule.deleted_at.is_(None),
        )
        .order_by(SpecialistSchedule.start_time)
        .all()
    )


def create_schedule(db: Session, payload: dict) -> SpecialistSchedule:
    schedule = SpecialistSchedule(**payload)
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    return schedule


def update_schedule(db: Session, schedule_id: int, payload: dict) -> None:
    payload["updated_at"] = datetime.utcnow()
    db.query(SpecialistSchedule).filter(SpecialistSchedule.id == schedule_id).update(payload)
    db.commit()


def soft_delete_schedule(db: Session, schedule_id: int) -> None:
    db.query(SpecialistSchedule).filter(SpecialistSchedule.id == schedule_id).update(
        {"deleted_at": datetime.utcnow()}
    )
    db.commit()


