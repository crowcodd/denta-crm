from sqlalchemy import Column, Integer, String, Text, DateTime
from .database import Base
from datetime import datetime
from utils.encryption import encrypt_data, decrypt_data

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    encrypted_fio = Column(String, nullable=False)
    encrypted_phone = Column(String, nullable=False)
    encrypted_passport = Column(String, nullable=False)
    encrypted_snils = Column(String, nullable=False)
    encrypted_info = Column(Text, nullable=True)
    encrypted_medical = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at = Column(DateTime, nullable=True)

    @property
    def fio(self):
        return decrypt_data(self.encrypted_fio)

    @fio.setter
    def fio(self, value):
        self.encrypted_fio = encrypt_data(value)

    @property
    def phone(self):
        return decrypt_data(self.encrypted_phone)

    @phone.setter
    def phone(self, value):
        self.encrypted_phone = encrypt_data(value)

    @property
    def passport(self):
        return decrypt_data(self.encrypted_passport)

    @passport.setter
    def passport(self, value):
        self.encrypted_passport = encrypt_data(value)

    @property
    def snils(self):
        return decrypt_data(self.encrypted_snils)

    @snils.setter
    def snils(self, value):
        self.encrypted_snils = encrypt_data(value)

    @property
    def info(self):
        return decrypt_data(self.encrypted_info)

    @info.setter
    def info(self, value):
        self.encrypted_info = encrypt_data(value)

    @property
    def medical(self):
        return decrypt_data(self.encrypted_medical)

    @medical.setter
    def medical(self, value):
        self.encrypted_medical = encrypt_data(value)