import subprocess
import os

# 先重新创建数据库并执行所有操作，捕获实际MySQL输出
mysql_cmds = """
DROP DATABASE IF EXISTS exp05;
CREATE DATABASE exp05;
USE exp05;

CREATE TABLE customer (
    c_id CHAR(6) PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    location VARCHAR(30),
    salary DECIMAL(8,2)
) DEFAULT CHARSET=utf8mb4;

CREATE TABLE bank (
    b_id CHAR(6) PRIMARY KEY,
    bank_name VARCHAR(30) NOT NULL
) DEFAULT CHARSET=utf8mb4;

CREATE TABLE deposite (
    d_id INT PRIMARY KEY AUTO_INCREMENT,
    c_id CHAR(6),
    b_id CHAR(6),
    dep_date DATE,
    amount DECIMAL(8,2),
    FOREIGN KEY (c_id) REFERENCES customer(c_id),
    FOREIGN KEY (b_id) REFERENCES bank(b_id)
) DEFAULT CHARSET=utf8mb4;

INSERT INTO customer (c_id, name, location, salary) VALUES
('101001', '孙萌', '广州', 1234),
('101002', '王琦', '南京', 3526),
('101003', '赵越', '北京', 6892),
('101004', '童彤', '海南', 3492);

INSERT INTO bank (b_id, bank_name) VALUES
('B0001', '工商银行'),
('B0002', '建设银行'),
('B0003', '中国银行'),
('B0004', '农业银行');

INSERT INTO deposite (d_id, c_id, b_id, dep_date, amount) VALUES
(1, '101001', 'B0001', '2011-04-05', 42526),
(2, '101002', 'B0003', '2012-12-02', 66500),
(3, '101003', 'B0002', '2018-11-21', 500000),
(4, '101004', 'B0004', '2020-03-02', 12987),
(5, '101001', 'B0002', '2015-09-02', 456),
(6, '101002', 'B0004', '2018-09-02', 99000),
(7, '101003', 'B0003', '2016-06-22', 35000),
(8, '101004', 'B0001', '2016-03-12', 67890),
(9, '101001', 'B0004', '2019-11-02', 400000),
(10, '101002', 'B0001', '2017-08-22', 12000),
(11, '101003', 'B0002', '2015-09-02', 12345.98),
(12, '101004', 'B0003', '2014-10-13', 5678.88);
"""

# 写入临时文件
tmpfile = 'D:\\DevelopCode\\Opencode\\_setup.sql'
with open(tmpfile, 'w', encoding='utf-8') as f:
    f.write(mysql_cmds)

# 执行
result = subprocess.run(
    ['mysql', '-u', 'root', '-p123456', '--default-character-set=utf8mb4'],
    input=mysql_cmds,
    capture_output=True,
    text=True,
    encoding='utf-8',
    cwd='D:\\DevelopCode\\Opencode'
)
print("STDERR:", result.stderr)
print("STDOUT:", result.stdout)
