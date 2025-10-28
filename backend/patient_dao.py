from database.db_config import DatabaseConfig
from backend.models import Patient, MedicalRecord
from typing import List


class PatientDAO:
    def __init__(self):
        self.db_config = DatabaseConfig()

    def add_patient(self, patient: Patient) -> int:
        """
        添加新病人
        :param patient: 病人对象
        :return: 新增病人的ID
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO patients (name, gender, age, phone, address) 
        VALUES (%s, %s, %s, %s, %s)
        """
        try:
            cursor.execute(sql, (patient.name, patient.gender, patient.age,
                                 patient.phone, patient.address))
            connection.commit()
            return cursor.lastrowid
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    def get_all_patients(self) -> List[Patient]:
        """
        获取所有病人
        :return: 病人列表
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = "SELECT id, name, gender, age, phone, address, created_at FROM patients"
        try:
            cursor.execute(sql)
            results = cursor.fetchall()
            patients = []
            for row in results:
                patient = Patient(
                    id=row[0],
                    name=row[1],
                    gender=row[2],
                    age=row[3],
                    phone=row[4],
                    address=row[5],
                    created_at=row[6]
                )
                patients.append(patient)
            return patients
        finally:
            cursor.close()
            connection.close()

    def get_patient_by_id(self, patient_id: int) -> Patient:
        """
        根据ID获取病人信息
        :param patient_id: 病人ID
        :return: 病人对象
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = "SELECT id, name, gender, age, phone, address, created_at FROM patients WHERE id = %s"
        try:
            cursor.execute(sql, (patient_id,))
            row = cursor.fetchone()
            if row:
                return Patient(
                    id=row[0],
                    name=row[1],
                    gender=row[2],
                    age=row[3],
                    phone=row[4],
                    address=row[5],
                    created_at=row[6]
                )
            else:
                return None
        finally:
            cursor.close()
            connection.close()

    def update_patient(self, patient: Patient):
        """
        更新病人信息
        :param patient: 病人对象
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = """
        UPDATE patients 
        SET name=%s, gender=%s, age=%s, phone=%s, address=%s 
        WHERE id=%s
        """
        try:
            cursor.execute(sql, (patient.name, patient.gender, patient.age,
                                 patient.phone, patient.address, patient.id))
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    def delete_patient(self, patient_id: int):
        """
        删除病人
        :param patient_id: 病人ID
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = "DELETE FROM patients WHERE id = %s"
        try:
            cursor.execute(sql, (patient_id,))
            connection.commit()
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()


class MedicalRecordDAO:
    def __init__(self):
        self.db_config = DatabaseConfig()

    def add_medical_record(self, record: MedicalRecord) -> int:
        """
        添加病历
        :param record: 病历对象
        :return: 新增病历的ID
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = """
        INSERT INTO medical_records (patient_id, diagnosis, prescription) 
        VALUES (%s, %s, %s)
        """
        try:
            cursor.execute(sql, (record.patient_id, record.diagnosis, record.prescription))
            connection.commit()
            return cursor.lastrowid
        except Exception as e:
            connection.rollback()
            raise e
        finally:
            cursor.close()
            connection.close()

    def get_records_by_patient_id(self, patient_id: int) -> List[MedicalRecord]:
        """
        根据病人ID获取病历
        :param patient_id: 病人ID
        :return: 病历列表
        """
        connection = self.db_config.get_connection()
        cursor = connection.cursor()

        sql = """
        SELECT id, patient_id, diagnosis, prescription, visit_date 
        FROM medical_records 
        WHERE patient_id = %s 
        ORDER BY visit_date DESC
        """
        try:
            cursor.execute(sql, (patient_id,))
            results = cursor.fetchall()
            records = []
            for row in results:
                record = MedicalRecord(
                    id=row[0],
                    patient_id=row[1],
                    diagnosis=row[2],
                    prescription=row[3],
                    visit_date=row[4]
                )
                records.append(record)
            return records
        finally:
            cursor.close()
            connection.close()