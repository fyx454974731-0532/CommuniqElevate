# -*- coding: utf-8 -*-
import sqlite3


class LoginDataBase:
    def __init__(self, data_path='database/login.db'):
        self.data_path = data_path
        with sqlite3.connect(self.data_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS userData (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    password TEXT NOT NULL,
                    role TEXT NOT NULL
                )
            """)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS writingData (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL UNIQUE,
                    description TEXT NOT NULL
                )
            """)
            conn.commit()

    def insert_userData(self, **kwargs):
        try:
            with sqlite3.connect(self.data_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO userData (username, password, role)'
                    'VALUES (?, ?, ?)',
                    (kwargs['username'], kwargs['password'], kwargs['role']))
                conn.commit()
            return {"success": True, "message": f"User {kwargs['username']} created successfully."}
        except sqlite3.IntegrityError:
            return {"success": False, "message": "Username already exists."}
    
    def query_userData(self, username):
        with sqlite3.connect(self.data_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT username, password, role FROM userData WHERE username=?", (username,))
            row = cursor.fetchone()
            if row:
                return {"success": True, "username": row[0], "password": row[1], "role": row[2]}
            else:
                return{"success": False}

    def insert_QData(self, **kwargs):
        try:
            with sqlite3.connect(self.data_path) as conn:
                cursor = conn.cursor()
                cursor.execute(
                    'INSERT INTO writingData (title, description)'
                    'VALUES (?, ?)',
                    (kwargs['title'], kwargs['description']))
                conn.commit()
            return {"success": True, "message": f"{kwargs['title']} created successfully."}
        except sqlite3.IntegrityError:
            return {"success": False, "message": f"{kwargs['title']} already exists."}

    def query_questions(self):
        with sqlite3.connect(self.data_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title FROM writingData")
            data = cursor.fetchall()
            return {"success": True, "questions": [{"id": row[0], "title": row[1]} for row in data]}
    
    def query_question_by_title(self, question_title):
        with sqlite3.connect(self.data_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title, description FROM writingData WHERE title=?", (question_title,))
            row = cursor.fetchone()
            if row:
                return {"success": True, "id": row[0], "title": row[1], "description": row[2]}
            return {"success": False, "error": "Question not found"}

    def query_data_by_text(self, filters):
        # 初始化基础查询语句
        query = "SELECT * FROM reservations"

        # 准备用于存储条件子句的列表和参数值的列表
        conditions = []
        params = []

        # 遍历 filters 字典，为每个筛选条件添加 SQL 语句的条件部分
        for key, value in filters.items():
            if value != '' and value is not None:
                conditions.append(f"{key} = ?")
                params.append(value)

        # 如果有任何条件被添加，将它们加到查询语句中
        if conditions:
            query += " WHERE " + " AND ".join(conditions)

        conn = sqlite3.connect(self.data_path)
        conn.row_factory = sqlite3.Row  # 可选，使得可以通过列名称访问数据
        cursor = conn.cursor()
        # 执行查询
        cursor.execute(query, params)

        # 获取所有查询结果
        rows = cursor.fetchall()

        all_data = []
        # 遍历结果集
        for row in rows:
            all_data.append(dict(row))  # 将每行转换为字典
        # 关闭游标和连接
        cursor.close()
        conn.close()
        return all_data

    def delete_data(self, filename):
        conn = sqlite3.connect(self.data_path)
        cursor = conn.cursor()
        # 执行查询
        cursor.execute("DELETE FROM reservations WHERE filename = ?", (filename,))
        delete_success = cursor.rowcount > 0
        # 关闭游标和连接
        cursor.close()
        conn.commit()
        conn.close()
        return delete_success


if __name__ == '__main__':
    pass
