import pymysql
from database.db_config import db_config
from backend.models import Patient, MedicalRecord, Medicine


class PatientDAO:
    """病人的数据访问对象"""

    def get_all_patients(self):
        """
        获取所有病人
        :return: 病人列表
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            cursor.execute('''
                SELECT id, name, gender, age, phone, address 
                FROM patients
            ''')
            rows = cursor.fetchall()
            
            patients = []
            for row in rows:
                patient = Patient(
                    id=row['id'],
                    name=row['name'],
                    gender=row['gender'],
                    age=row['age'],
                    phone=row['phone'],
                    address=row['address']
                )
                patients.append(patient)
            
            return patients
        except Exception as e:
            raise e
        finally:
            if connection:
                connection.close()

    def add_patient(self, patient):
        """
        添加新病人
        :param patient: Patient对象
        :return: 新病人的ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                INSERT INTO patients (name, gender, age, phone, address)
                VALUES (%s, %s, %s, %s, %s)
            ''', (patient.name, patient.gender, patient.age, patient.phone, patient.address))
            patient_id = cursor.lastrowid
            connection.commit()
            return patient_id
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()

    def update_patient(self, patient):
        """
        更新病人信息
        :param patient: Patient对象
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                UPDATE patients 
                SET name=%s, gender=%s, age=%s, phone=%s, address=%s
                WHERE id=%s
            ''', (patient.name, patient.gender, patient.age, patient.phone, patient.address, patient.id))
            connection.commit()
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()

    def delete_patient(self, patient_id):
        """
        删除病人
        :param patient_id: 病人ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('DELETE FROM patients WHERE id = %s', (patient_id,))
            connection.commit()
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()


class MedicalRecordDAO:
    """病历数据访问对象"""

    def get_records_by_patient_id(self, patient_id):
        """
        根据病人ID获取病历记录
        :param patient_id: 病人ID
        :return: 病历记录列表
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            cursor.execute('''
                SELECT id, patient_id, diagnosis, prescription, visit_date
                FROM medical_records
                WHERE patient_id = %s
                ORDER BY visit_date DESC
            ''', (patient_id,))
            rows = cursor.fetchall()
            
            records = []
            for row in rows:
                record = MedicalRecord(
                    id=row['id'],
                    patient_id=row['patient_id'],
                    diagnosis=row['diagnosis'],
                    prescription=row['prescription'],
                    visit_date=row['visit_date']
                )
                records.append(record)
            
            return records
        except Exception as e:
            raise e
        finally:
            if connection:
                connection.close()

    def add_medical_record(self, record):
        """
        添加病历记录
        :param record: MedicalRecord对象
        :return: 新病历记录的ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                INSERT INTO medical_records (patient_id, diagnosis, prescription, visit_date)
                VALUES (%s, %s, %s, %s)
            ''', (record.patient_id, record.diagnosis, record.prescription, record.visit_date))
            record_id = cursor.lastrowid
            connection.commit()
            return record_id
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()


class MedicineDAO:
    """药材数据访问对象"""

    def get_all_medicines(self):
        """
        获取所有药材
        :return: 药材列表
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            cursor.execute('''
                SELECT id, name, description, quantity, unit
                FROM medicines
            ''')
            rows = cursor.fetchall()
            
            medicines = []
            for row in rows:
                medicine = Medicine(
                    id=row['id'],
                    name=row['name'],
                    description=row['description'],
                    quantity=row['quantity'],
                    unit=row['unit']
                )
                medicines.append(medicine)
            
            return medicines
        except Exception as e:
            raise e
        finally:
            if connection:
                connection.close()

    def add_medicine(self, medicine):
        """
        添加新药材
        :param medicine: Medicine对象
        :return: 新药材的ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                INSERT INTO medicines (name, description, quantity, unit)
                VALUES (%s, %s, %s, %s)
            ''', (medicine.name, medicine.description, medicine.quantity, medicine.unit))
            medicine_id = cursor.lastrowid
            connection.commit()
            return medicine_id
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()

    def update_medicine(self, medicine):
        """
        更新药材信息
        :param medicine: Medicine对象
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                UPDATE medicines
                SET name=%s, description=%s, quantity=%s, unit=%s
                WHERE id=%s
            ''', (medicine.name, medicine.description, medicine.quantity, medicine.unit, medicine.id))
            connection.commit()
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()

    def delete_medicine(self, medicine_id):
        """
        删除药材
        :param medicine_id: 药材ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('DELETE FROM medicines WHERE id = %s', (medicine_id,))
            connection.commit()
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()