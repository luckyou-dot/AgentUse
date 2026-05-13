USE exp05;

-- ========== (6) 孙萌的所有存款记录金额均增加10000 ==========
SELECT '--- (6) 孙萌存款增加10000 ---' AS step;
UPDATE deposite SET amount = amount + 10000 WHERE c_id = (SELECT c_id FROM customer WHERE name = '孙萌');
SELECT d.d_id, c.name, b.bank_name, d.amount FROM deposite d JOIN customer c ON d.c_id = c.c_id JOIN bank b ON d.b_id = b.b_id WHERE c.name = '孙萌';

-- ========== (7) 工商银行2011-04-05存款金额加100000 ==========
SELECT '--- (7) 工商银行2011-04-05存款加100000 ---' AS step;
UPDATE deposite SET amount = amount + 100000 WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行') AND dep_date = '2011-04-05';
SELECT * FROM deposite WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行') AND dep_date = '2011-04-05';

-- ========== (8) 王琦在中国银行的存款记录银行标识修改为建设银行 ==========
SELECT '--- (8) 王琦存款银行改为建设银行 ---' AS step;
UPDATE deposite SET b_id = (SELECT b_id FROM bank WHERE bank_name = '建设银行') WHERE c_id = (SELECT c_id FROM customer WHERE name = '王琦') AND b_id = (SELECT b_id FROM bank WHERE bank_name = '中国银行');
SELECT d.d_id, c.name, b.bank_name, d.amount FROM deposite d JOIN customer c ON d.c_id = c.c_id JOIN bank b ON d.b_id = b.b_id WHERE c.name = '王琦';

-- ========== (9) salary低于5000且在建行有存款记录的客户salary变为2倍 ==========
SELECT '--- (9) 工资低于5000且建行有存款的客户工资翻倍 ---' AS step;
UPDATE customer SET salary = salary * 2 WHERE salary < 5000 AND c_id IN (SELECT c_id FROM deposite WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '建设银行'));
SELECT * FROM customer;

-- ========== (10) 查询2011-04-05存款客户信息 ==========
SELECT '--- (10) 2011-04-05存款客户 ---' AS step;
SELECT d.c_id AS 客户ID, c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND d.dep_date = '2011-04-05';

-- ========== (11) 赵越在建设银行的存款信息 ==========
SELECT '--- (11) 赵越在建行存款信息 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名, d.b_id AS 银行标识, b.bank_name AS 银行名称, d.dep_date AS 存款日期, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name = '赵越' AND b.bank_name = '建设银行';

-- ========== (12) 农业银行存款金额排名前五 ==========
SELECT '--- (12) 农行存款前五 ---' AS step;
SELECT c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND b.bank_name = '农业银行'
ORDER BY d.amount DESC
LIMIT 5;

-- ========== (13) 姓"童"的客户存款信息 ==========
SELECT '--- (13) 姓童的客户存款 ---' AS step;
SELECT c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name LIKE '童%';

-- ========== (14) 孙萌的存款信息 - 三种方式 ==========
SELECT '--- (14-1) INNER JOIN 显式连接 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d
INNER JOIN customer c ON d.c_id = c.c_id
INNER JOIN bank b ON d.b_id = b.b_id
WHERE c.name = '孙萌';

SELECT '--- (14-2) 子查询 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名,
    (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS 银行名称,
    d.amount AS 存款金额
FROM deposite d, customer c
WHERE d.c_id = c.c_id AND c.name = '孙萌';

SELECT '--- (14-3) WHERE隐式连接 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND c.name = '孙萌';

-- ========== (15) 工商银行存款>=10000 - 三种方式 ==========
SELECT '--- (15-1) INNER JOIN 显式连接 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d
INNER JOIN customer c ON d.c_id = c.c_id
INNER JOIN bank b ON d.b_id = b.b_id
WHERE b.bank_name = '工商银行' AND d.amount >= 10000;

SELECT '--- (15-2) 子查询 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名,
    (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS 银行名称,
    d.amount AS 存款金额
FROM deposite d, customer c
WHERE d.c_id = c.c_id
    AND d.b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行')
    AND d.amount >= 10000;

SELECT '--- (15-3) WHERE隐式连接 ---' AS step;
SELECT c.c_id AS 客户ID, c.name AS 客户姓名, b.bank_name AS 银行名称, d.amount AS 存款金额
FROM deposite d, customer c, bank b
WHERE d.c_id = c.c_id AND d.b_id = b.b_id AND b.bank_name = '工商银行' AND d.amount >= 10000;
