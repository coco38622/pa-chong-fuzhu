-- Active: 1754143827230@@127.0.0.1@3306

-- 创建一张表
-- NOT NULL 所有字段必填，不能为空
CREATE TABLE IF NOT EXISTS tianmei(
    id iNTEGER PRIMARY KEY,
    username TEXT NOT NULL,
    age INTEGER NOT NULL,
    sweet INTEGER NOT NULL
);

-- 插入数据
INSERT INTO tianmei (username, age, sweet) VALUES ('sunminglang',10,-1);

CREATE TABLE IF NOT EXISTS allstd(
    id INTEGER PRIMARY KEY,
    stdname TEXT NOT NULL,
    class_name TEXT NOT NULL,
    score INTEGER NOT NULL,
    age INTEGER NOT NULL,
    sex TEXT NOT NULL,
    stdnumber INTEGER NOT NULL
);