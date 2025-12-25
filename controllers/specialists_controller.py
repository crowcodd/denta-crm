from repositories.specialists import (
    get_specialists,
    create_specialist,
    update_specialist,
    delete_specialist,
)
from repositories.services import get_services
from models.database import SessionLocal

def get_specialists_data():
    db = SessionLocal()
    try:
        specialists = get_specialists(db)
        result = []
        for s in specialists:
            services_names = ", ".join(sorted(svc.name for svc in s.services))
            result.append(
                {"fio": s.fio, "phone": s.phone, "services": services_names}
            )
        return result
    finally:
        db.close()

def add_specialist(data):
    db = SessionLocal()
    try:
        services_str = data.pop("services", "") or ""
        names = [
            part.strip()
            for part in services_str.split(",")
            if part.strip()
        ]

        specialist = create_specialist(db, data)

        if names:
            all_services = get_services(db)
            by_name = {s.name: s for s in all_services}
            specialist.services = [
                by_name[name] for name in names if name in by_name
            ]
            db.commit()
    finally:
        db.close()

def edit_specialist(index, data):
    db = SessionLocal()
    try:
        specialists = get_specialists(db)
        if 0 <= index < len(specialists):
            services_str = data.pop("services", "") or ""
            names = [
                part.strip()
                for part in services_str.split(",")
                if part.strip()
            ]

            specialist = specialists[index]
            update_specialist(db, specialist.id, data)

            all_services = get_services(db)
            by_name = {s.name: s for s in all_services}
            specialist.services = [
                by_name[name] for name in names if name in by_name
            ]
            db.commit()
    finally:
        db.close()

def remove_specialist(index):
    db = SessionLocal()
    try:
        specialists = get_specialists(db)
        if 0 <= index < len(specialists):
            delete_specialist(db, specialists[index].id)
    finally:
        db.close()