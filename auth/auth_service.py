import traceback
from backend.user_dao import UserDAO
from backend.models import User


class AuthService:
    """认证服务"""

    def __init__(self):
        self.user_dao = UserDAO()

    def get_all_users(self):
        """
        获取所有用户
        :return: 用户列表
        """
        try:
            users = self.user_dao.get_all_users()
            return users
        except Exception as e:
            print(f"获取用户列表时出错: {e}")
            traceback.print_exc()
            # 返回空列表而不是抛出异常，确保系统可以继续运行
            return []

    def authenticate_user(self, username):
        """
        验证用户（简单验证，实际项目中应该有密码验证等）
        :param username: 用户名
        :return: User对象或None
        """
        if not username:
            return None

        try:
            user = self.user_dao.get_user_by_username(username)
            return user
        except Exception as e:
            print(f"验证用户时出错: {e}")
            traceback.print_exc()
            return None

    def add_user(self, username, is_admin=False):
        """
        添加新用户
        :param username: 用户名
        :param is_admin: 是否为管理员
        :return: 新用户的ID
        """
        if not username:
            raise ValueError("用户名不能为空")

        try:
            # 检查用户是否已存在
            existing_user = self.user_dao.get_user_by_username(username)
            if existing_user:
                raise ValueError("用户已存在")

            user = User(
                username=username,
                is_admin=is_admin,
                is_super_admin=False  # 只有默认的ADMIN是超级管理员
            )

            return self.user_dao.add_user(user)
        except Exception as e:
            print(f"添加用户时出错: {e}")
            traceback.print_exc()
            raise