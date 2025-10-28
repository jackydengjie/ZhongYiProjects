import sys
import os

# 添加項目根目錄到Python路徑
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QPushButton, QLabel, QComboBox, QMessageBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont
from auth.auth_service import AuthService

# 繁體字轉換
from opencc import OpenCC
cc = OpenCC('s2t')  # 簡體到繁體


class LoginWindow(QMainWindow):
    """登入視窗"""

    def __init__(self):
        super().__init__()
        self.auth_service = AuthService()
        self.init_ui()

    def init_ui(self):
        # 設置視窗屬性
        self.setWindowTitle(cc.convert("XXX综合信息管理平台 - 登录"))
        self.setFixedSize(400, 300)

        # 創建中央視窗部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # 創建主佈局
        main_layout = QVBoxLayout(central_widget)
        main_layout.setSpacing(20)
        main_layout.setContentsMargins(50, 50, 50, 50)

        # 標題標籤
        title_label = QLabel(cc.convert("XXX综合信息管理平台"))
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        main_layout.addWidget(title_label)

        # 登入表單區域
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setSpacing(15)

        # 用戶選擇標籤和下拉框
        user_label = QLabel(cc.convert("选择登录人员:"))
        self.user_combo = QComboBox()
        self.user_combo.setMinimumHeight(30)
        self.load_users()

        # 登入按鈕
        self.login_button = QPushButton(cc.convert("登录"))
        self.login_button.setMinimumHeight(35)
        self.login_button.clicked.connect(self.login)

        # 添加组件到表单布局
        form_layout.addWidget(user_label)
        form_layout.addWidget(self.user_combo)
        form_layout.addWidget(self.login_button)

        # 添加表单到主布局
        main_layout.addWidget(form_widget)

        # 添加弹簧以美化布局
        main_layout.addStretch()

    def load_users(self):
        """載入所有用戶到下拉框"""
        self.user_combo.clear()
        try:
            users = self.auth_service.get_all_users()
            if not users:
                # 如果沒有用戶，新增預設的ADMIN用戶提示
                self.user_combo.addItem(cc.convert("ADMIN (預設管理員)"), None)
                return
                
            for user in users:
                self.user_combo.addItem(user.username, user)
        except Exception as e:
            QMessageBox.critical(self, cc.convert("錯誤"), cc.convert(f"載入用戶列表失敗: {str(e)}"))
            print(f"載入用戶列表時出錯: {e}")

    def login(self):
        """處理登入邏輯"""
        current_index = self.user_combo.currentIndex()
        if current_index < 0:
            QMessageBox.warning(self, cc.convert("警告"), cc.convert("請選擇一個用戶"))
            return

        selected_user = self.user_combo.currentData()
        if not selected_user:
            # 如果沒有選擇用戶數據，創建預設的ADMIN用戶
            from backend.models import User
            selected_user = User(username="ADMIN", is_admin=True, is_super_admin=True)

        # 打开主窗口
        from ui.main_window import MainWindow
        self.main_window = MainWindow(selected_user)
        self.main_window.show()
        self.close()


def main():
    app = QApplication(sys.argv)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()