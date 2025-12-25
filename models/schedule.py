from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class SpecialistSchedule(Base):
    __tablename__ = "specialist_schedules"

    id = Column(Integer, primary_key=True, index=True)

    specialist_id = Column(Integer, ForeignKey("specialists.id"), nullable=False, index=True)

    date = Column(String, nullable=False, index=True)

    start_time = Column(String, nullable=False)
    end_time = Column(String, nullable=False)

    room = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

    specialist = relationship("Specialist", back_populates="schedules")