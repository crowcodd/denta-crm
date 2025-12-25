from datetime import datetime

from repositories.appointments import (
    get_appointments_by_date,
    get_appointments_by_date_and_specialist,
    get_appointments_by_date_time,
    get_appointment,
    create_appointment,
    update_appointment,
    delete_appointment,
)
from repositories.clients import get_clients
from repositories.specialists import get_specialists
from repositories.services import get_services
from models.database import SessionLocal
from repositories.schedules import get_schedules_for_specialist_and_date

def get_appointments_for_date(date, specialist_id=None):
    db = SessionLocal()
    try:
        if specialist_id:
            appointments = get_appointments_by_date_and_specialist(db, date, specialist_id)
        else:
            appointments = get_appointments_by_date(db, date)
        return [
            {
                "id": a.id,
                "date": a.date,
                "time": a.time,
                "client": a.patient.fio,
                "specialist": a.specialist.fio,
                "service": a.service.name,
                "comment": a.comment or "",
            }
            for a in appointments
        ]
    finally:
        db.close()

def get_appointments_for_slot(date, time, specialist_id=None):
    db = SessionLocal()
    try:
        appointments = get_appointments_by_date_time(db, date, time)
        if specialist_id:
            appointments = [a for a in appointments if a.specialist_id == specialist_id]
        return [
            {
                "id": a.id,
                "date": a.date,
                "time": a.time,
                "client": a.patient.fio,
                "specialist": a.specialist.fio,
                "service": a.service.name,
                "comment": a.comment or "",
            }
            for a in appointments
        ]
    finally:
        db.close()

def get_clients_list():
    db = SessionLocal()
    try:
        clients = get_clients(db)
        return [c.fio for c in clients]
    finally:
        db.close()

def get_specialists_list():
    db = SessionLocal()
    try:
        specialists = get_specialists(db)
        return [s.fio for s in specialists]
    finally:
        db.close()

def get_services_list():
    db = SessionLocal()
    try:
        services = get_services(db)
        return [(s.name, s.duration) for s in services]
    finally:
        db.close()

def add_appointment(data):
    db = SessionLocal()
    try:
        clients = get_clients(db)
        specialists = get_specialists(db)
        services = get_services(db)
        client_fio = data.pop("client")
        specialist_fio = data.pop("specialist")
        service_name = data.pop("service")
        client = next((c for c in clients if c.fio == client_fio), None)
        specialist = next((s for s in specialists if s.fio == specialist_fio), None)
        service = next((s for s in services if s.name == service_name), None)

        if not (client and specialist and service):
            raise ValueError("Не удалось определить клиента, врача или услугу.")

        # Проверка: врач действительно выполняет эту услугу (many-to-many)
        allowed_service_ids = {svc.id for svc in specialist.services}
        if allowed_service_ids and service.id not in allowed_service_ids:
            raise ValueError(
                f"Врач «{specialist.fio}» не выполняет услугу «{service.name}». "
                "Выберите услугу из списка, который он оказывает."
            )

        date_str = data["date"]
        time_str = data["time"]

        # Проверка: врач вообще работает в это время (по расписанию)
        schedules = get_schedules_for_specialist_and_date(db, specialist.id, date_str)
        if not schedules:
            raise ValueError("На выбранную дату у врача нет рабочего расписания.")

        try:
            t = datetime.strptime(time_str, "%H:%M").time()
        except ValueError:
            raise ValueError("Неверный формат времени, используйте HH:MM.")

        in_schedule = False
        for sch in schedules:
            try:
                st = datetime.strptime(sch.start_time, "%H:%M").time()
                et = datetime.strptime(sch.end_time, "%H:%M").time()
            except ValueError:
                # Если в расписании кривое время – считаем этот слот недействительным
                continue
            if st <= t < et:
                in_schedule = True
                break

        if not in_schedule:
            raise ValueError("Врач не работает в это время согласно расписанию.")

        # Проверка: нет других записей к этому врачу на ту же дату/время
        existing = get_appointments_by_date_time(db, date_str, time_str)
        for a in existing:
            if a.specialist_id == specialist.id:
                raise ValueError(
                    "У этого специалиста уже есть запись в это время. "
                    "Нельзя записать нескольких клиентов к одному врачу на одно и то же время."
                )

        data["patient_id"] = client.id
        data["specialist_id"] = specialist.id
        data["service_id"] = service.id
        appointment = create_appointment(db, data)
        return {
            "id": appointment.id,
            "date": appointment.date,
            "time": appointment.time,
            "client": appointment.patient.fio,
            "specialist": appointment.specialist.fio,
            "service": appointment.service.name,
        }
    finally:
        db.close()

def edit_appointment(appointment_id, data):
    db = SessionLocal()
    try:
        clients = get_clients(db)
        specialists = get_specialists(db)
        services = get_services(db)
        client_fio = data.pop("client")
        specialist_fio = data.pop("specialist")
        service_name = data.pop("service")
        client = next((c for c in clients if c.fio == client_fio), None)
        specialist = next((s for s in specialists if s.fio == specialist_fio), None)
        service = next((s for s in services if s.name == service_name), None)

        if not (client and specialist and service):
            raise ValueError("Не удалось определить клиента, врача или услугу.")

        allowed_service_ids = {svc.id for svc in specialist.services}
        if allowed_service_ids and service.id not in allowed_service_ids:
            raise ValueError(
                f"Врач «{specialist.fio}» не выполняет услугу «{service.name}». "
                "Выберите услугу из списка, который он оказывает."
            )

        date_str = data["date"]
        time_str = data["time"]

        schedules = get_schedules_for_specialist_and_date(db, specialist.id, date_str)
        if not schedules:
            raise ValueError("На выбранную дату у врача нет рабочего расписания.")

        try:
            t = datetime.strptime(time_str, "%H:%M").time()
        except ValueError:
            raise ValueError("Неверный формат времени, используйте HH:MM.")

        in_schedule = False
        for sch in schedules:
            try:
                st = datetime.strptime(sch.start_time, "%H:%M").time()
                et = datetime.strptime(sch.end_time, "%H:%M").time()
            except ValueError:
                continue
            if st <= t < et:
                in_schedule = True
                break

        if not in_schedule:
            raise ValueError("Врач не работает в это время согласно расписанию.")

        existing = get_appointments_by_date_time(db, date_str, time_str)
        for a in existing:
            if a.id == appointment_id:
                continue
            if a.specialist_id == specialist.id:
                raise ValueError(
                    "У этого специалиста уже есть другая запись в это время. "
                    "Нельзя записать нескольких клиентов к одному врачу на одно и то же время."
                )

        data["patient_id"] = client.id
        data["specialist_id"] = specialist.id
        data["service_id"] = service.id
        update_appointment(db, appointment_id, data)
        appointment = get_appointment(db, appointment_id)
        return {
            "id": appointment.id,
            "date": appointment.date,
            "time": appointment.time,
            "client": appointment.patient.fio,
            "specialist": appointment.specialist.fio,
            "service": appointment.service.name,
        }
    finally:
        db.close()

def remove_appointment(appointment_id):
    db = SessionLocal()
    try:
        delete_appointment(db, appointment_id)
    finally:
        db.close()