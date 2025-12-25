import sys
from PySide6.QtWidgets import QApplication
from models.database import engine, Base
from models import Specialist, Service, Patient, Appointment, SpecialistSchedule
from views.main_window import MainWindow
from styles.styles import APP_QSS

# Create tables
Base.metadata.create_all(bind=engine)

# Populate with mock data if empty
from models.database import SessionLocal
from models import Specialist, Service, Patient, Appointment

db = SessionLocal()

# --- SERVICES ---
if not db.query(Service).first():
    caries = Service(
        name="Лечение кариеса простое",
        price="1.600 руб",
        duration="40 минут",
    )
    prosthetics = Service(
        name="Протезирование 1 зуб под ключ",
        price="22.500 руб",
        duration="360 минут",
    )

    db.add_all([caries, prosthetics])
    db.commit()
else:
    caries = db.query(Service).filter_by(name="Лечение кариеса простое").first()
    prosthetics = db.query(Service).filter_by(name="Протезирование 1 зуб под ключ").first()

# --- SPECIALISTS ---
if not db.query(Specialist).first():
    spec1 = Specialist(
        fio="Тестов Тест Тестович",
        phone="88003812959",
        services=[prosthetics],  # 👈 many-to-many
    )

    spec2 = Specialist(
        fio="Иванов Иван Иванович",
        phone="89990001122",
        services=[caries],
    )

    db.add_all([spec1, spec2])
    db.commit()

# --- PATIENT ---
if not db.query(Patient).first():
    patient = Patient(
        fio="Петров Пётр Петрович",
        phone="89991234567",
        passport="4510 123456",
        snils="123-456-789 00",
        info="",
        medical="Аллергия на лидокаин",
    )
    db.add(patient)
    db.commit()
else:
    patient = db.query(Patient).first()

# --- APPOINTMENT ---
if not db.query(Appointment).first():
    specialist = db.query(Specialist).first()
    service = specialist.services[0] if specialist and specialist.services else None

    if patient and specialist and service:
        appointment = Appointment(
            date="01.01.2026",
            time="10:00",
            patient_id=patient.id,
            specialist_id=specialist.id,
            service_id=service.id,
        )
        db.add(appointment)
        db.commit()
        
db.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(APP_QSS)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())