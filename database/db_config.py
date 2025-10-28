import pymysql
from pymysql.connections import Connection


class DatabaseConfig:
    def __init__(self):
        # 请根据您的MySQL安装情况修改以下配置
        self.host = '14.153.183.134'      # MySQL服务器地址
        self.port = 3306             # MySQL端口
        self.user = 'root'           # MySQL用户名
        self.password = '123456'           # MySQL密码（如果设置的话）
        self.database = 'hospital_management'  # 数据库名
        self.charset = 'utf8mb4'

    def get_connection(self) -> Connection:
        """
        获取数据库连接
        :return: pymysql数据库连接对象
        """
        try:
            connection = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset=self.charset,
                autocommit=True,
                connect_timeout=30,
                read_timeout=30,
                write_timeout=30,
                sql_mode='NO_AUTO_VALUE_ON_ZERO',
                init_command='SET SESSION TRANSACTION ISOLATION LEVEL READ COMMITTED',
                ssl_disabled=True  # 禁用SSL以避免连接问题
            )
            return connection
        except pymysql.err.OperationalError as e:
            error_msg = f"数据库连接失败: {e}\n\n"
            error_msg += "请检查以下配置:\n"
            error_msg += f"  主机: {self.host}\n"
            error_msg += f"  端口: {self.port}\n"
            error_msg += f"  用户名: {self.user}\n"
            error_msg += f"  数据库: {self.database}\n\n"
            
            if e.args[0] == 2003:
                error_msg += "可能的原因:\n"
                error_msg += "  1. MySQL服务未启动\n"
                error_msg += "  2. 主机地址或端口不正确\n"
                error_msg += "  3. 防火墙阻止了连接\n"
                error_msg += "\n解决方法:\n"
                error_msg += "  1. 确保MySQL服务正在运行\n"
                error_msg += "  2. 运行 complete_db_init.py 脚本初始化数据库:\n"
                error_msg += "     python complete_db_init.py\n"
            elif e.args[0] == 1045:
                error_msg += "用户名或密码不正确，请检查配置\n"
            elif e.args[0] == 1049:
                error_msg += f"数据库 '{self.database}' 不存在\n"
                error_msg += "请先创建数据库或运行 complete_db_init.py 脚本\n"
                
            raise Exception(error_msg)
        except Exception as e:
            raise Exception(f"数据库连接失败: {e}")


# 初始化数据库实例
db_config = DatabaseConfig()