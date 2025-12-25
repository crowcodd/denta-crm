from typing import List, Dict

from models.database import SessionLocal
from repositories.schedules import (
    get_schedules_for_specialist,
    create_schedule,
    update_schedule,
    soft_delete_schedule,
)
from repositories.specialists import get_specialists


def _serialize_schedule_item(item) -> Dict:
    return {
        "id": item.id,
        "date": item.date,
        "start_time": item.start_time,
        "end_time": item.end_time,
        "room": item.room,
    }


def get_specialist_with_index(index: int):
    db = SessionLocal()
    try:
        specialists = get_specialists(db)
        if 0 <= index < len(specialists):
            return specialists[index]
        return None
    finally:
        db.close()


def get_schedule_for_specialist(specialist_id: int) -> List[dict]:
    db = SessionLocal()
    try:
        items = get_schedules_for_specialist(db, specialist_id)
        return [_serialize_schedule_item(i) for i in items]
    finally:
        db.close()


def add_schedule_for_specialist(specialist_id: int, data: dict) -> None:
    """
    data: dict с ключами date, start_time, end_time, room
    """
    payload = {
        "specialist_id": specialist_id,
        "date": data["date"],
        "start_time": data["start_time"],
        "end_time": data["end_time"],
        "room": data["room"],
    }
    db = SessionLocal()
    try:
        create_schedule(db, payload)
    finally:
        db.close()


def edit_schedule_item(specialist_id: int, index: int, data: dict) -> None:
    db = SessionLocal()
    try:
        items = get_schedules_for_specialist(db, specialist_id)
        if 0 <= index < len(items):
            schedule_id = items[index].id
            payload = {
                "date": data["date"],
                "start_time": data["start_time"],
                "end_time": data["end_time"],
                "room": data["room"],
            }
            update_schedule(db, schedule_id, payload)
    finally:
        db.close()


def remove_schedule_item(specialist_id: int, index: int) -> None:
    db = SessionLocal()
    try:
        items = get_schedules_for_specialist(db, specialist_id)
        if 0 <= index < len(items):
            schedule_id = items[index].id
            soft_delete_schedule(db, schedule_id)
    finally:
        db.close()


