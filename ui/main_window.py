from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QTabWidget,
                             QLabel, QPushButton, QLineEdit, QTextEdit, QFormLayout,
                             QGroupBox, QTableWidget, QTableWidgetItem, QMessageBox,
                             QApplication, QComboBox, QSpinBox, QCheckBox, QGridLayout,
                             QDialog, QAbstractItemView)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from backend.models import User
from auth.auth_service import AuthService
from backend.data_dao import PatientDAO, MedicalRecordDAO, MedicineDAO
import datetime

# 繁體字轉換
from opencc import OpenCC
cc = OpenCC('s2t')  # 簡體到繁體


class MainWindow(QMainWindow):
    """主視窗"""

    def __init__(self, user: User):
        super().__init__()
        self.current_user = user
        self.auth_service = AuthService()
        self.patient_dao = PatientDAO()
        self.medical_record_dao = MedicalRecordDAO()
        self.medicine_dao = MedicineDAO()
        
        self.init_ui()

    def init_ui(self):
        # 設置視窗屬性
        self.setWindowTitle(cc.convert(f"XXX綜合資訊管理平台 - 歡迎, {self.current_user.username}"))
        self.setGeometry(100, 100, 1000, 700)

        # 創建中央視窗部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # 標題標籤
        title_label = QLabel(cc.convert("XXX綜合資訊管理平台"))
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px;")
        main_layout.addWidget(title_label)

        # 創建標籤頁
        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)

        # 藥材資訊錄入標籤頁（僅管理員和超級管理員可見）
        if self.current_user.is_admin or self.current_user.is_super_admin:
            self.medicine_tab = QWidget()
            self.tab_widget.addTab(self.medicine_tab, cc.convert("藥材資訊錄入"))
            self.setup_medicine_tab()

        # 病歷資訊錄入標籤頁（所有用戶都可見）
        self.medical_record_tab = QWidget()
        self.tab_widget.addTab(self.medical_record_tab, cc.convert("病歷資訊錄入"))
        self.setup_medical_record_tab()

        # 新增人員標籤頁（僅超級管理員可見）
        if self.current_user.is_super_admin:
            self.add_user_tab = QWidget()
            self.tab_widget.addTab(self.add_user_tab, cc.convert("新增人員"))
            self.setup_add_user_tab()

    def setup_medicine_tab(self):
        """設置藥材資訊錄入標籤頁"""
        layout = QHBoxLayout(self.medicine_tab)

        # 藥材資訊錄入區域
        medicine_group = QGroupBox(cc.convert("藥材資訊錄入"))
        medicine_layout = QFormLayout()

        # 藥材名稱和部位
        name_part_layout = QHBoxLayout()
        self.medicine_name_input = QLineEdit()
        self.medicine_part_combo = QComboBox()
        self.medicine_part_combo.addItems([cc.convert("根"), cc.convert("莖"), cc.convert("葉")])
        
        name_part_layout.addWidget(self.medicine_name_input)
        name_part_layout.addWidget(QLabel(cc.convert("部位:")))
        name_part_layout.addWidget(self.medicine_part_combo)
        
        medicine_layout.addRow(QLabel(cc.convert("藥材名稱:")), name_part_layout)

        # 藥材數量和單位
        quantity_unit_layout = QHBoxLayout()
        self.medicine_quantity_input = QSpinBox()
        self.medicine_quantity_input.setMaximum(999999)
        self.medicine_unit_combo = QComboBox()
        self.medicine_unit_combo.addItems(["G", "KG"])
        self.medicine_unit_combo.setCurrentText("G")  # 默認為G
        
        quantity_unit_layout.addWidget(self.medicine_quantity_input)
        quantity_unit_layout.addWidget(self.medicine_unit_combo)
        
        medicine_layout.addRow(QLabel(cc.convert("數量:")), quantity_unit_layout)

        self.add_medicine_btn = QPushButton(cc.convert("新增藥材"))
        self.add_medicine_btn.clicked.connect(self.add_medicine)
        medicine_layout.addRow(self.add_medicine_btn)

        medicine_group.setLayout(medicine_layout)
        layout.addWidget(medicine_group)

        # 藥材列表區域
        medicine_list_group = QGroupBox(cc.convert("藥材列表"))
        medicine_list_layout = QVBoxLayout()
        
        self.medicine_table = QTableWidget(0, 5)
        self.medicine_table.setHorizontalHeaderLabels([
            cc.convert("名稱"), 
            cc.convert("部位"), 
            cc.convert("數量"), 
            cc.convert("單位"), 
            cc.convert("操作")
        ])
        self.medicine_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.medicine_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        
        medicine_list_layout.addWidget(self.medicine_table)
        medicine_list_group.setLayout(medicine_list_layout)
        layout.addWidget(medicine_list_group)
        
        # 載入藥材數據
        self.load_medicines()

    def setup_medical_record_tab(self):
        """設置病歷資訊錄入標籤頁"""
        layout = QHBoxLayout(self.medical_record_tab)

        # 病歷資訊錄入區域
        record_group = QGroupBox(cc.convert("病歷資訊錄入"))
        record_layout = QFormLayout()

        # 病人選擇
        self.patient_combo = QComboBox()
        self.load_patients()

        self.diagnosis_input = QTextEdit()
        self.diagnosis_input.setMaximumHeight(100)
        self.prescription_input = QTextEdit()
        self.prescription_input.setMaximumHeight(100)

        record_layout.addRow(QLabel(cc.convert("選擇病人:")), self.patient_combo)
        record_layout.addRow(QLabel(cc.convert("診斷結果:")), self.diagnosis_input)
        record_layout.addRow(QLabel(cc.convert("處方:")), self.prescription_input)

        self.add_record_btn = QPushButton(cc.convert("新增病歷"))
        self.add_record_btn.clicked.connect(self.add_medical_record)
        record_layout.addRow(self.add_record_btn)

        record_group.setLayout(record_layout)
        layout.addWidget(record_group)

        # 病人列表區域
        patient_group = QGroupBox(cc.convert("病人列表"))
        patient_layout = QVBoxLayout()
        
        self.patient_table = QTableWidget(0, 5)
        self.patient_table.setHorizontalHeaderLabels([
            cc.convert("姓名"), 
            cc.convert("性別"), 
            cc.convert("年齡"), 
            cc.convert("電話"), 
            cc.convert("地址")
        ])
        self.patient_table.resizeColumnsToContents()
        
        patient_layout.addWidget(self.patient_table)
        patient_group.setLayout(patient_layout)
        layout.addWidget(patient_group)
        
        # 載入病人數據
        self.load_patients_table()

    def setup_add_user_tab(self):
        """設置新增人員標籤頁"""
        layout = QVBoxLayout(self.add_user_tab)

        form_group = QGroupBox(cc.convert("新增新用戶"))
        form_layout = QFormLayout()

        self.new_username_input = QLineEdit()
        self.is_admin_checkbox = QCheckBox(cc.convert("設為管理員"))

        form_layout.addRow(QLabel(cc.convert("用戶名:")), self.new_username_input)
        form_layout.addRow(self.is_admin_checkbox)

        self.add_user_btn = QPushButton(cc.convert("新增用戶"))
        self.add_user_btn.clicked.connect(self.add_user)
        form_layout.addRow(self.add_user_btn)

        form_group.setLayout(form_layout)
        layout.addWidget(form_group)

        # 用戶列表
        layout.addWidget(QLabel(cc.convert("用戶列表:")))
        self.user_table = QTableWidget(0, 3)
        self.user_table.setHorizontalHeaderLabels([
            cc.convert("用戶名"), 
            cc.convert("管理員"), 
            cc.convert("超級管理員")
        ])
        layout.addWidget(self.user_table)

        self.load_users()

    def load_patients(self):
        """載入病人列表到下拉框"""
        self.patient_combo.clear()
        try:
            patients = self.patient_dao.get_all_patients()
            for patient in patients:
                self.patient_combo.addItem(cc.convert(f"{patient.name} (ID: {patient.id})"), patient)
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"載入病人列表失敗: {str(e)}"))

    def load_patients_table(self):
        """載入病人列表到表格"""
        try:
            patients = self.patient_dao.get_all_patients()
            self.patient_table.setRowCount(len(patients))

            for row, patient in enumerate(patients):
                self.patient_table.setItem(row, 0, QTableWidgetItem(patient.name))
                self.patient_table.setItem(row, 1, QTableWidgetItem(patient.gender))
                self.patient_table.setItem(row, 2, QTableWidgetItem(str(patient.age)))
                self.patient_table.setItem(row, 3, QTableWidgetItem(patient.phone))
                self.patient_table.setItem(row, 4, QTableWidgetItem(patient.address))
                
            self.patient_table.resizeColumnsToContents()
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"載入病人列表失敗: {str(e)}"))

    def load_medicines(self):
        """載入藥材列表到表格"""
        try:
            medicines = self.medicine_dao.get_all_medicines()
            self.medicine_table.setRowCount(len(medicines))

            for row, medicine in enumerate(medicines):
                self.medicine_table.setItem(row, 0, QTableWidgetItem(medicine.name))
                self.medicine_table.setItem(row, 1, QTableWidgetItem(medicine.description))  # 部位存儲在description欄位
                self.medicine_table.setItem(row, 2, QTableWidgetItem(str(medicine.quantity)))
                self.medicine_table.setItem(row, 3, QTableWidgetItem(medicine.unit))
                
                # 新增刪除按鈕
                delete_btn = QPushButton(cc.convert("刪除"))
                delete_btn.clicked.connect(lambda checked, mid=medicine.id: self.delete_medicine(mid))
                self.medicine_table.setCellWidget(row, 4, delete_btn)
                
            self.medicine_table.resizeColumnsToContents()
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"載入藥材列表失敗: {str(e)}"))

    def load_users(self):
        """載入用戶列表到表格"""
        try:
            users = self.auth_service.get_all_users()
            self.user_table.setRowCount(len(users))

            for row, user in enumerate(users):
                self.user_table.setItem(row, 0, QTableWidgetItem(user.username))
                
                is_admin_item = QTableWidgetItem(cc.convert("是") if user.is_admin else cc.convert("否"))
                is_admin_item.setFlags(is_admin_item.flags() & ~Qt.ItemIsEditable)
                self.user_table.setItem(row, 1, is_admin_item)
                
                is_super_admin_item = QTableWidgetItem(cc.convert("是") if user.is_super_admin else cc.convert("否"))
                is_super_admin_item.setFlags(is_super_admin_item.flags() & ~Qt.ItemIsEditable)
                self.user_table.setItem(row, 2, is_super_admin_item)
                
            self.user_table.resizeColumnsToContents()
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"載入用戶列表失敗: {str(e)}"))

    def add_medicine(self):
        """新增藥材"""
        name = self.medicine_name_input.text().strip()
        part = self.medicine_part_combo.currentText()
        full_name = f"{name}({part})" if name else ""
        quantity = self.medicine_quantity_input.value()
        unit = self.medicine_unit_combo.currentText()

        if not name:
            QMessageBox.warning(self, cc.convert("警告"), cc.convert("藥材名稱不能為空"))
            return

        try:
            from backend.models import Medicine
            medicine = Medicine(
                name=full_name,
                description=part,  # 存儲部位資訊
                quantity=quantity,
                unit=unit
            )
            
            self.medicine_dao.add_medicine(medicine)
            QMessageBox.information(self, cc.convert("成功"), cc.convert("藥材新增成功"))
            
            # 清空輸入框
            self.medicine_name_input.clear()
            self.medicine_quantity_input.setValue(0)
            
            # 重新載入藥材列表
            self.load_medicines()
            
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"新增藥材失敗: {str(e)}"))

    def delete_medicine(self, medicine_id):
        """刪除藥材"""
        reply = QMessageBox.question(
            self, 
            cc.convert("確認刪除"), 
            cc.convert("確定要刪除選中的藥材嗎？"), 
            QMessageBox.Yes | QMessageBox.No, 
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                self.medicine_dao.delete_medicine(medicine_id)
                QMessageBox.information(self, cc.convert("成功"), cc.convert("藥材刪除成功"))
                # 重新載入藥材列表
                self.load_medicines()
            except Exception as e:
                QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"刪除藥材失敗: {str(e)}"))

    def add_medical_record(self):
        """新增病歷"""
        current_index = self.patient_combo.currentIndex()
        if current_index < 0:
            QMessageBox.warning(self, cc.convert("警告"), cc.convert("請選擇一個病人"))
            return

        patient = self.patient_combo.currentData()
        diagnosis = self.diagnosis_input.toPlainText().strip()
        prescription = self.prescription_input.toPlainText().strip()

        if not diagnosis:
            QMessageBox.warning(self, cc.convert("警告"), cc.convert("診斷結果不能為空"))
            return

        try:
            from backend.models import MedicalRecord
            record = MedicalRecord(
                patient_id=patient.id,
                diagnosis=diagnosis,
                prescription=prescription,
                visit_date=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
            
            self.medical_record_dao.add_medical_record(record)
            QMessageBox.information(self, cc.convert("成功"), cc.convert("病歷新增成功"))
            
            # 清空輸入框
            self.diagnosis_input.clear()
            self.prescription_input.clear()
            
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"新增病歷失敗: {str(e)}"))

    def add_user(self):
        """新增用戶"""
        username = self.new_username_input.text().strip()
        is_admin = self.is_admin_checkbox.isChecked()

        if not username:
            QMessageBox.warning(self, cc.convert("警告"), cc.convert("用戶名不能為空"))
            return

        try:
            self.auth_service.add_user(username, is_admin)
            QMessageBox.information(self, cc.convert("成功"), cc.convert("用戶新增成功"))
            
            # 清空輸入框
            self.new_username_input.clear()
            self.is_admin_checkbox.setChecked(False)
            
            # 重新載入用戶列表
            self.load_users()
            
        except ValueError as e:
            QMessageBox.warning(self, cc.convert("警告"), str(e))
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"新增用戶失敗: {str(e)}"))


def main():
    """用於測試的主函數"""
    import sys
    app = QApplication(sys.argv)
    
    # 創建一個測試用戶
    from backend.models import User
    user = User(username="TEST_USER", is_admin=True, is_super_admin=False)
    
    # 創建主視窗
    window = MainWindow(user)
    window.show()
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()