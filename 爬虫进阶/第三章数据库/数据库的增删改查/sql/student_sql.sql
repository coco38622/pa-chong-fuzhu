-- Active: 1753199905579@@127.0.0.1@3306
-- 创建表
CREATE Table IF NOT EXISTS test_sql (
    id INTEGER PRIMARY KEY ,
    username TEXT,
    password TEXT,
    is_vip INTEGER,
    class_name TEXT
);

-- 插入一条数据
INSERT INTO hyy_data (username, password, is_vip, class_name) VALUES(
    'hyy7',
    123456,
    1,
    'python'
);

-- 删除一条数据
-- 删除id = 1 的数据
DELETE FROM hyy_data WHERE id = 1;
-- 删除username = 'hyy7' 的数据
DELETE FROM hyy_data WHERE username = 'hyy7';

-- 修改一条数据

-- 将id = 2 的数据中的username改为'hyy',password改为012345
UPDATE hyy_data SET username = 'hyy' , password = 012345 WHERE id = 2;

-- 查询一条数据
-- 查询id = 2 的数据
SELECT * FROM hyy_data WHERE id = 2;

-- 查询表中的所有数据
SELECT * FROM hyy_data;

-- 查询hyy_data表中的所有username
SELECT username FROM hyy_data;
