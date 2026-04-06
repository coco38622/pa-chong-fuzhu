-- Active: 1750700684363@@127.0.0.1@3306

-- 创建一个用户表，名为users
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY,
    name TEXT
);

--创建学生表,表名stdent
--字段 id 整数型 备注： 学生的ID
--字段 name 字符型 20 个字符长度，备注：学生的姓名
--字段 age 整数型 备注：学生的年龄
--字段 gender 字符型 1 个字符长度，备注：学生的性别

CREATE TABLE IF NOT EXISTS stdent(
    id INTEGER PRIMARY KEY,
    name TEXT,
    std_card INTEGER,
    std_age INTEGER
);


