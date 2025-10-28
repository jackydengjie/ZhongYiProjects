import pymysql
import sys
import os

# 添加項目路徑到Python路徑
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_config import db_config

# 繁體字轉換
from opencc import OpenCC
cc = OpenCC('s2t')  # 簡體到繁體


def init_database():
    """
    初始化資料庫表結構
    """
    print(cc.convert("正在連接資料庫..."))
    
    # 首先確保資料庫存在
    connection = None
    try:
        connection = db_config.get_connection()
        print(cc.convert("✓ 資料庫連接成功"))
    except Exception as e:
        print(cc.convert(f"✗ 資料庫連接失敗: {e}"))
        print(cc.convert("\n請按以下步驟檢查:"))
        print(cc.convert("1. 確保MySQL服務正在運行"))
        print(cc.convert("2. 檢查database/db_config.py中的連接參數是否正確"))
        print(cc.convert("3. 確保MySQL已正確安裝並配置"))
        return
    finally:
        if connection:
            connection.close()

    connection = None
    try:
        connection = db_config.get_connection()
        cursor = connection.cursor()

        # 創建用戶表
        print(cc.convert("正在創建用戶表..."))
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(100) UNIQUE NOT NULL,
                is_admin BOOLEAN DEFAULT FALSE,
                is_super_admin BOOLEAN DEFAULT FALSE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # 創建病人表
        print(cc.convert("正在創建病人表..."))
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS patients (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                gender VARCHAR(10) NOT NULL,
                age INT NOT NULL,
                phone VARCHAR(20),
                address TEXT
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # 創建病歷表
        print(cc.convert("正在創建病歷表..."))
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS medical_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                patient_id INT NOT NULL,
                diagnosis TEXT NOT NULL,
                prescription TEXT,
                visit_date DATETIME,
                FOREIGN KEY (patient_id) REFERENCES patients (id) ON DELETE CASCADE
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # 創建藥材表
        print(cc.convert("正在創建藥材表..."))
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS medicines (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                description TEXT,
                quantity INT DEFAULT 0,
                unit VARCHAR(20)
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
        ''')

        # 檢查是否已存在ADMIN用戶
        cursor.execute("SELECT COUNT(*) as count FROM users WHERE username = 'ADMIN'")
        result = cursor.fetchone()
        
        if result[0] == 0:
            # 插入預設超級管理員
            print(cc.convert("正在創建預設超級管理員帳戶..."))
            cursor.execute('''
                INSERT INTO users (username, is_admin, is_super_admin)
                VALUES (%s, %s, %s)
            ''', ('ADMIN', True, True))
            print(cc.convert("✓ 預設超級管理員已創建"))
        else:
            print(cc.convert("✓ 預設超級管理員已存在"))

        connection.commit()
        print(cc.convert("✓ 資料庫初始化完成"))
        
    except Exception as e:
        print(cc.convert(f"✗ 資料庫初始化失敗: {e}"))
        import traceback
        traceback.print_exc()
    finally:
        if connection:
            connection.close()


def check_admin_user():
    """
    檢查ADMIN用戶是否存在
    """
    connection = None
    try:
        connection = db_config.get_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT id, username, is_admin, is_super_admin FROM users WHERE username = 'ADMIN'")
        result = cursor.fetchone()
        
        if result:
            print(cc.convert(f"✓ 找到ADMIN用戶: ID={result[0]}, username={result[1]}, is_admin={result[2]}, is_super_admin={result[3]}"))
            return True
        else:
            print(cc.convert("✗ 未找到ADMIN用戶"))
            return False
    except Exception as e:
        print(cc.convert(f"✗ 檢查ADMIN用戶時出錯: {e}"))
        return False
    finally:
        if connection:
            connection.close()


if __name__ == "__main__":
    init_database()
    print(cc.convert("\n檢查ADMIN用戶:"))
    check_admin_user()