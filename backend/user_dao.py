import pymysql
from database.db_config import db_config
from backend.models import User


class UserDAO:
    """用户数据访问对象"""

    def get_all_users(self):
        """
        获取所有用户
        :return: 用户列表
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            cursor.execute('SELECT id, username, is_admin, is_super_admin FROM users')
            rows = cursor.fetchall()
            
            users = []
            for row in rows:
                user = User(
                    id=row['id'],
                    username=row['username'],
                    is_admin=row['is_admin'],
                    is_super_admin=row['is_super_admin']
                )
                users.append(user)
            
            return users
        except Exception as e:
            raise e
        finally:
            if connection:
                connection.close()

    def get_user_by_username(self, username):
        """
        根据用户名获取用户
        :param username: 用户名
        :return: 用户对象或None
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor(pymysql.cursors.DictCursor)
            cursor.execute(
                'SELECT id, username, is_admin, is_super_admin FROM users WHERE username = %s',
                (username,)
            )
            row = cursor.fetchone()
            
            if row:
                return User(
                    id=row['id'],
                    username=row['username'],
                    is_admin=row['is_admin'],
                    is_super_admin=row['is_super_admin']
                )
            return None
        except Exception as e:
            raise e
        finally:
            if connection:
                connection.close()

    def add_user(self, user):
        """
        添加新用户
        :param user: User对象
        :return: 新用户的ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('''
                INSERT INTO users (username, is_admin, is_super_admin)
                VALUES (%s, %s, %s)
            ''', (user.username, user.is_admin, user.is_super_admin))
            user_id = cursor.lastrowid
            connection.commit()
            return user_id
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()

    def delete_user(self, user_id):
        """
        删除用户
        :param user_id: 用户ID
        """
        connection = None
        try:
            connection = db_config.get_connection()
            cursor = connection.cursor()
            cursor.execute('DELETE FROM users WHERE id = %s', (user_id,))
            connection.commit()
        except Exception as e:
            if connection:
                connection.rollback()
            raise e
        finally:
            if connection:
                connection.close()