from repositories.services import get_services, create_service, update_service, delete_service
from models.database import SessionLocal

def get_services_data():
    db = SessionLocal()
    try:
        services = get_services(db)
        return [{"name": s.name, "price": s.price, "duration": s.duration} for s in services]
    finally:
        db.close()

def add_service(data):
    db = SessionLocal()
    try:
        create_service(db, data)
    finally:
        db.close()

def edit_service(index, data):
    db = SessionLocal()
    try:
        services = get_services(db)
        if 0 <= index < len(services):
            update_service(db, services[index].id, data)
    finally:
        db.close()

def remove_service(index):
    db = SessionLocal()
    try:
        services = get_services(db)
        if 0 <= index < len(services):
            delete_service(db, services[index].id)
    finally:
        db.close()