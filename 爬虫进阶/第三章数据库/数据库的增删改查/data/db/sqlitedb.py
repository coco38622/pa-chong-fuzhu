import sqlite3
import os

# sqlite数据库类
class DataBaseSqlite():
    def __init__(self, openfile):
        # 确保数据库文件所在的目录存在
        # self._ensure_directory_exists(openfile)
        
        # 尝试去连接数据库
        try:
            # 用.connect()方法连接数据库文件，返回一个Connection对象
            self.connect = sqlite3.connect(openfile)
            print(f"[INFO] 连接数据库 {openfile} 成功")
        except sqlite3.Error as e:
            print(f"[ERROR] 连接数据库失败: {str(e)}")
    
# 添加数据
    def Add_data(self, table, data):
        """
        添加数据
        参数 table: 表名
        参数 data: 字典类型，包含要添加的数据
        """
        # 获取游标，为了执行SQL语句
        cursor = self.connect.cursor()
         # 从字典中动态提取字段名和值
        fields = list(data.keys())
        values = list(data.values())
        # 动态构建sql语法
        insert_sql = f"INSERT INTO {table} ({','.join(fields)}) VALUES ({','.join(['?']*len(fields))})"
        try:
            # 执行sql语句
            cursor.execute(insert_sql, values)
            # 提交事务
            self.connect.commit()
            print("[INFO] 数据添加成功")
        except sqlite3.Error as e:
            print(f"[ERROR] 数据添加失败: {str(e)}")
            # 回滚事务
            self.connect.rollback()

        # 关闭游标
        cursor.close()

# 删除数据
    def DeleData(self, table, data):
        # 获取光标
        cursor = self.connect.cursor()
        # 动态构成删除条件
        tiaojian = " and ".join([f"{key}=?" for key in data.keys()])
        # 动态组成sql语句
        delete_sql = f"delete from {table} where {tiaojian}"
        # 尝试执行sql
        try:
            cursor.execute(delete_sql, tuple(data.values()))
            self.connect.commit()
            print("[INFO] 数据删除成功")
        except sqlite3.Error as e:
            print(f"[ERROR] 数据删除失败: {str(e)}")
            # 回滚事务
            self.connect.rollback()
        # 关闭光标
        cursor.close()

    # 修改数据
    def update_data(self, table, data, condition):
        """
        修改数据
        参数 table: 表名
        参数 data: 字典类型，包含要修改的数据
        参数 condition: 字典类型，包含修改条件
        """
        cursor = self.connect.cursor()
        # 动态构建更新语句
        set_clause = ", ".join([f"{key}=?" for key in data.keys()])
        where_clause = " AND ".join([f"{key}=?" for key in condition.keys()])
        update_sql = f"UPDATE {table} SET {set_clause} WHERE {where_clause}"
        
        try:
            cursor.execute(update_sql, list(data.values()) + list(condition.values()))
            self.connect.commit()
            print("[INFO] 数据更新成功")
        except sqlite3.Error as e:
            print(f"[ERROR] 数据更新失败: {str(e)}")
            self.connect.rollback()
        
        cursor.close()
    # 关闭链接
    def close(self):
        self.connect.close()
        print("[INFO] 数据库连接已关闭")
        