from sqlalchemy import Column, Integer, String, DateTime, Table, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


specialist_services = Table(
    "specialist_services",
    Base.metadata,
    Column("specialist_id", Integer, ForeignKey("specialists.id"), primary_key=True),
    Column("service_id", Integer, ForeignKey("services.id"), primary_key=True),
)


class Specialist(Base):
    __tablename__ = "specialists"

    id = Column(Integer, primary_key=True, index=True)
    fio = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

    # Расписание врача (рабочие слоты)
    schedules = relationship(
        "SpecialistSchedule",
        back_populates="specialist",
        lazy="selectin",
    )

    # Услуги, которые выполняет врач
    services = relationship(
        "Service",
        secondary=specialist_services,
        back_populates="specialists",
        lazy="selectin",
    )