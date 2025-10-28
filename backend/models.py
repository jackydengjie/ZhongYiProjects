from dataclasses import dataclass
from typing import Optional


@dataclass
class User:
    """用户模型"""
    id: Optional[int] = None
    username: str = ""
    is_admin: bool = False
    is_super_admin: bool = False


@dataclass
class Patient:
    """病人模型"""
    id: Optional[int] = None
    name: str = ""
    gender: str = ""
    age: int = 0
    phone: str = ""
    address: str = ""


@dataclass
class MedicalRecord:
    """病历模型"""
    id: Optional[int] = None
    patient_id: int = 0
    diagnosis: str = ""
    prescription: str = ""
    visit_date: Optional[str] = None


@dataclass
class Medicine:
    """药材模型"""
    id: Optional[int] = None
    name: str = ""
    description: str = ""
    quantity: int = 0
    unit: str = ""