from typing import List, Optional
from backend.models import Patient, MedicalRecord
from backend.patient_dao import PatientDAO, MedicalRecordDAO


class PatientService:
    """病人业务逻辑服务类"""

    def __init__(self):
        self.patient_dao = PatientDAO()
        self.medical_record_dao = MedicalRecordDAO()

    def add_patient(self, name: str, gender: str, age: int, phone: str = "", address: str = "") -> int:
        """
        添加新病人

        Args:
            name: 病人姓名
            gender: 性别
            age: 年龄
            phone: 电话号码
            address: 地址

        Returns:
            新添加的病人ID

        Raises:
            ValueError: 当必填字段为空或年龄无效时
            Exception: 数据库操作异常
        """
        # 验证必填字段
        if not name or not name.strip():
            raise ValueError("姓名不能为空")
        if not gender or not gender.strip():
            raise ValueError("性别不能为空")
        if age <= 0:
            raise ValueError("年龄必须为正整数")

        patient = Patient(
            name=name.strip(),
            gender=gender.strip(),
            age=age,
            phone=phone.strip() if phone else "",
            address=address.strip() if address else ""
        )

        try:
            return self.patient_dao.add_patient(patient)
        except Exception as e:
            raise Exception(f"添加病人失败: {str(e)}")

    def get_all_patients(self) -> List[Patient]:
        """
        获取所有病人

        Returns:
            病人列表
        """
        try:
            return self.patient_dao.get_all_patients()
        except Exception as e:
            raise Exception(f"获取病人列表失败: {str(e)}")

    def get_patient_by_id(self, patient_id: int) -> Optional[Patient]:
        """
        根据ID获取病人

        Args:
            patient_id: 病人ID

        Returns:
            病人对象，如果未找到则返回None
        """
        if patient_id <= 0:
            raise ValueError("病人ID必须为正整数")

        try:
            return self.patient_dao.get_patient_by_id(patient_id)
        except Exception as e:
            raise Exception(f"获取病人信息失败: {str(e)}")

    def update_patient(self, patient_id: int, name: str, gender: str, age: int,
                       phone: str = "", address: str = "") -> bool:
        """
        更新病人信息

        Args:
            patient_id: 病人ID
            name: 病人姓名
            gender: 性别
            age: 年龄
            phone: 电话号码
            address: 地址

        Returns:
            更新是否成功

        Raises:
            ValueError: 当必填字段为空或参数无效时
            Exception: 数据库操作异常
        """
        # 验证参数
        if patient_id <= 0:
            raise ValueError("病人ID必须为正整数")
        if not name or not name.strip():
            raise ValueError("姓名不能为空")
        if not gender or not gender.strip():
            raise ValueError("性别不能为空")
        if age <= 0:
            raise ValueError("年龄必须为正整数")

        # 检查病人是否存在
        patient = self.get_patient_by_id(patient_id)
        if not patient:
            raise ValueError(f"未找到ID为{patient_id}的病人")

        # 更新病人信息
        patient.name = name.strip()
        patient.gender = gender.strip()
        patient.age = age
        patient.phone = phone.strip() if phone else ""
        patient.address = address.strip() if address else ""

        try:
            self.patient_dao.update_patient(patient)
            return True
        except Exception as e:
            raise Exception(f"更新病人信息失败: {str(e)}")

    def delete_patient(self, patient_id: int) -> bool:
        """
        删除病人

        Args:
            patient_id: 病人ID

        Returns:
            删除是否成功

        Raises:
            ValueError: 当病人ID无效时
            Exception: 数据库操作异常
        """
        if patient_id <= 0:
            raise ValueError("病人ID必须为正整数")

        # 检查病人是否存在
        patient = self.get_patient_by_id(patient_id)
        if not patient:
            raise ValueError(f"未找到ID为{patient_id}的病人")

        try:
            self.patient_dao.delete_patient(patient_id)
            return True
        except Exception as e:
            raise Exception(f"删除病人失败: {str(e)}")

    def add_medical_record(self, patient_id: int, diagnosis: str, prescription: str = "") -> int:
        """
        为病人添加病历

        Args:
            patient_id: 病人ID
            diagnosis: 诊断结果
            prescription: 处方

        Returns:
            新添加的病历ID

        Raises:
            ValueError: 当必填字段为空或病人不存在时
            Exception: 数据库操作异常
        """
        # 验证参数
        if patient_id <= 0:
            raise ValueError("病人ID必须为正整数")
        if not diagnosis or not diagnosis.strip():
            raise ValueError("诊断结果不能为空")

        # 检查病人是否存在
        patient = self.get_patient_by_id(patient_id)
        if not patient:
            raise ValueError(f"未找到ID为{patient_id}的病人")

        record = MedicalRecord(
            patient_id=patient_id,
            diagnosis=diagnosis.strip(),
            prescription=prescription.strip() if prescription else ""
        )

        try:
            return self.medical_record_dao.add_medical_record(record)
        except Exception as e:
            raise Exception(f"添加病历失败: {str(e)}")

    def get_medical_records(self, patient_id: int) -> List[MedicalRecord]:
        """
        获取病人的所有病历

        Args:
            patient_id: 病人ID

        Returns:
            病历列表

        Raises:
            ValueError: 当病人ID无效时
            Exception: 数据库操作异常
        """
        if patient_id <= 0:
            raise ValueError("病人ID必须为正整数")

        # 检查病人是否存在
        patient = self.get_patient_by_id(patient_id)
        if not patient:
            raise ValueError(f"未找到ID为{patient_id}的病人")

        try:
            return self.medical_record_dao.get_records_by_patient_id(patient_id)
        except Exception as e:
            raise Exception(f"获取病历列表失败: {str(e)}")