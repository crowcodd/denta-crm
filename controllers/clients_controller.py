from repositories.clients import get_clients, create_client, update_client, delete_client
from models.database import SessionLocal

def get_clients_data():
    db = SessionLocal()
    try:
        clients = get_clients(db)
        return [{"fio": c.fio, "phone": c.phone, "passport": c.passport, "snils": c.snils, "info": c.info or "", "medical": c.medical or ""} for c in clients]
    finally:
        db.close()

def add_client(data):
    db = SessionLocal()
    try:
        create_client(db, data)
    finally:
        db.close()

def edit_client(index, data):
    db = SessionLocal()
    try:
        clients = get_clients(db)
        if 0 <= index < len(clients):
            update_client(db, clients[index].id, data)
    finally:
        db.close()

def remove_client(index):
    db = SessionLocal()
    try:
        clients = get_clients(db)
        if 0 <= index < len(clients):
            delete_client(db, clients[index].id)
    finally:
        db.close()