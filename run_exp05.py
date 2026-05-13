import pymysql
import sys

conn = pymysql.connect(
    host='localhost',
    user='root',
    password='123456',
    charset='utf8mb4'
)
cursor = conn.cursor()

cursor.execute("DROP DATABASE IF EXISTS exp05")
cursor.execute("CREATE DATABASE exp05")
cursor.execute("USE exp05")

# 创建表
cursor.execute("""CREATE TABLE customer (
    c_id CHAR(6) PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    location VARCHAR(30),
    salary DECIMAL(8,2)
)""")
cursor.execute("""CREATE TABLE bank (
    b_id CHAR(6) PRIMARY KEY,
    bank_name VARCHAR(30) NOT NULL
)""")
cursor.execute("""CREATE TABLE deposite (
    d_id INT PRIMARY KEY AUTO_INCREMENT,
    c_id CHAR(6),
    b_id CHAR(6),
    dep_date DATE,
    amount DECIMAL(8,2),
    FOREIGN KEY (c_id) REFERENCES customer(c_id),
    FOREIGN KEY (b_id) REFERENCES bank(b_id)
)""")

# 插入数据
cursor.executemany("INSERT INTO customer (c_id, name, location, salary) VALUES (%s, %s, %s, %s)",
    [('101001', '孙萌', '广州', 1234),
     ('101002', '王琦', '南京', 3526),
     ('101003', '赵越', '北京', 6892),
     ('101004', '童彤', '海南', 3492)])

cursor.executemany("INSERT INTO bank (b_id, bank_name) VALUES (%s, %s)",
    [('B0001', '工商银行'),
     ('B0002', '建设银行'),
     ('B0003', '中国银行'),
     ('B0004', '农业银行')])

cursor.executemany("INSERT INTO deposite (d_id, c_id, b_id, dep_date, amount) VALUES (%s, %s, %s, %s, %s)",
    [(1, '101001', 'B0001', '2011-04-05', 42526),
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
     (12, '101004', 'B0003', '2014-10-13', 5678.88)])

conn.commit()

# ========== (6) ==========
print('--- (6) 孙萌存款增加10000 ---')
cursor.execute("UPDATE deposite SET amount = amount + 10000 WHERE c_id = (SELECT c_id FROM customer WHERE name = '孙萌')")
conn.commit()
cursor.execute("""SELECT d.d_id, c.name, b.bank_name, d.amount 
                  FROM deposite d JOIN customer c ON d.c_id = c.c_id 
                  JOIN bank b ON d.b_id = b.b_id WHERE c.name = '孙萌'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  d_id={row[0]}, name={row[1]}, bank={row[2]}, amount={row[3]:.2f}')

# ========== (7) ==========
print('\n--- (7) 工商银行2011-04-05存款加100000 ---')
cursor.execute("UPDATE deposite SET amount = amount + 100000 WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行') AND dep_date = '2011-04-05'")
conn.commit()
cursor.execute("""SELECT d.d_id, c.name, b.bank_name, d.amount
                  FROM deposite d JOIN customer c ON d.c_id = c.c_id
                  JOIN bank b ON d.b_id = b.b_id
                  WHERE b.bank_name = '工商银行' AND d.dep_date = '2011-04-05'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  d_id={row[0]}, name={row[1]}, bank={row[2]}, amount={row[3]:.2f}')

# ========== (8) ==========
print('\n--- (8) 王琦中国银行->建设银行 ---')
cursor.execute("""UPDATE deposite SET b_id = (SELECT b_id FROM bank WHERE bank_name = '建设银行') 
                  WHERE c_id = (SELECT c_id FROM customer WHERE name = '王琦') 
                  AND b_id = (SELECT b_id FROM bank WHERE bank_name = '中国银行')""")
conn.commit()
cursor.execute("""SELECT d.d_id, c.name, b.bank_name, d.amount 
                  FROM deposite d JOIN customer c ON d.c_id = c.c_id 
                  JOIN bank b ON d.b_id = b.b_id WHERE c.name = '王琦'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  d_id={row[0]}, name={row[1]}, bank={row[2]}, amount={row[3]:.2f}')

# ========== (9) ==========
print('\n--- (9) salary<5000且建行有存款的客户salary翻倍 ---')
cursor.execute("""UPDATE customer SET salary = salary * 2 
                  WHERE salary < 5000 AND c_id IN (
                      SELECT c_id FROM deposite WHERE b_id = (
                          SELECT b_id FROM bank WHERE bank_name = '建设银行'
                      )
                  )""")
conn.commit()
cursor.execute("SELECT * FROM customer")
rows = cursor.fetchall()
for row in rows:
    print(f'  c_id={row[0]}, name={row[1]}, location={row[2]}, salary={row[3]:.2f}')

# ========== (10) ==========
print('\n--- (10) 2011-04-05存款客户 ---')
cursor.execute("""SELECT d.c_id AS '客户ID', c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND d.dep_date = '2011-04-05'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

# ========== (11) ==========
print('\n--- (11) 赵越在建设银行的存款信息 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名', d.b_id AS '银行标识', 
                         b.bank_name AS '银行名称', d.dep_date AS '存款日期', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name = '赵越' AND b.bank_name = '建设银行'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行标识={row[2]}, 银行名称={row[3]}, 日期={row[4]}, 金额={row[5]:.2f}')

# ========== (12) ==========
print('\n--- (12) 农业银行存款前五 ---')
cursor.execute("""SELECT c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND b.bank_name = '农业银行'
                  ORDER BY d.amount DESC
                  LIMIT 5""")
rows = cursor.fetchall()
for row in rows:
    print(f'  姓名={row[0]}, 银行={row[1]}, 金额={row[2]:.2f}')

# ========== (13) ==========
print('\n--- (13) 姓童的客户存款信息 ---')
cursor.execute("""SELECT c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name LIKE '童%'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  姓名={row[0]}, 银行={row[1]}, 金额={row[2]:.2f}')

# ========== (14) ==========
print('\n--- (14-1) INNER JOIN 显式连接 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d
                  INNER JOIN customer c ON d.c_id = c.c_id
                  INNER JOIN bank b ON d.b_id = b.b_id
                  WHERE c.name = '孙萌'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

print('\n--- (14-2) 子查询 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名',
                         (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS '银行名称',
                         d.amount AS '存款金额'
                  FROM deposite d, customer c
                  WHERE d.c_id = c.c_id AND c.name = '孙萌'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

print('\n--- (14-3) WHERE隐式连接 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name = '孙萌'""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

# ========== (15) ==========
print('\n--- (15-1) INNER JOIN 显式连接 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d
                  INNER JOIN customer c ON d.c_id = c.c_id
                  INNER JOIN bank b ON d.b_id = b.b_id
                  WHERE b.bank_name = '工商银行' AND d.amount >= 10000""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

print('\n--- (15-2) 子查询 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名',
                         (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS '银行名称',
                         d.amount AS '存款金额'
                  FROM deposite d, customer c
                  WHERE d.c_id = c.c_id
                      AND d.b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行')
                      AND d.amount >= 10000""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

print('\n--- (15-3) WHERE隐式连接 ---')
cursor.execute("""SELECT c.c_id AS '客户ID', c.name AS '客户姓名', b.bank_name AS '银行名称', d.amount AS '存款金额'
                  FROM deposite d, customer c, bank b
                  WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND b.bank_name = '工商银行' AND d.amount >= 10000""")
rows = cursor.fetchall()
for row in rows:
    print(f'  客户ID={row[0]}, 姓名={row[1]}, 银行={row[2]}, 金额={row[3]:.2f}')

cursor.close()
conn.close()
