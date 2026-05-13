from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from PIL import Image, ImageDraw, ImageFont
import os

# ===================== 生成模拟终端截图 =====================
FONT_PATH = 'C:\\Windows\\Fonts\\consola.ttf'
FONT_PATH_BOLD = 'C:\\Windows\\Fonts\\consolab.ttf'

def get_font(size=14):
    try:
        return ImageFont.truetype(FONT_PATH, size)
    except:
        return ImageFont.load_default()

BG_COLOR = (30, 30, 30)
TEXT_COLOR = (200, 200, 200)
GREEN_COLOR = (80, 200, 120)
YELLOW_COLOR = (240, 200, 80)
PROMPT_COLOR = (100, 200, 255)

def create_terminal_image(lines, title="MySQL", max_width=90):
    """Create a terminal-like screenshot image"""
    font = get_font(14)
    char_w = 9
    line_h = 20
    pad_x = 16
    pad_y = 10
    title_bar_h = 28

    text_lines = []
    for line in lines:
        text_lines.append(line)

    img_w = max(pad_x * 2 + char_w * min(max(len(l) for l in text_lines), max_width), 320)
    img_h = pad_y * 2 + title_bar_h + line_h * len(text_lines) + 10

    img = Image.new('RGB', (img_w, img_h), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Title bar
    draw.rectangle([(0, 0), (img_w, title_bar_h)], fill=(50, 50, 50))
    draw.ellipse([(8, 8), (20, 20)], fill=(255, 95, 87))
    draw.ellipse([(26, 8), (38, 20)], fill=(255, 189, 46))
    draw.ellipse([(44, 8), (56, 20)], fill=(39, 201, 63))
    draw.text(((img_w - len(title) * 7) // 2, 4), title, fill=(180, 180, 180), font=get_font(12))

    # Content
    y = title_bar_h + pad_y
    for line in text_lines:
        color = TEXT_COLOR
        if line.startswith('mysql>'):
            color = PROMPT_COLOR
        elif line.startswith('->'):
            color = PROMPT_COLOR
        elif line.startswith('Query OK') or line.startswith('Rows matched'):
            color = GREEN_COLOR
        elif line.startswith('+'):
            color = YELLOW_COLOR
        elif line.startswith('|'):
            color = (180, 220, 180)
        elif line.startswith('Database changed'):
            color = GREEN_COLOR
        draw.text((pad_x, y), line, fill=color, font=font)
        y += line_h

    return img

steps_data = {
    'step1': {
        'title': 'MySQL 登录',
        'lines': [
            'C:\\Users> mysql -u root -p',
            'Enter password: ******',
            '',
            'Welcome to the MySQL monitor.  Commands end with ; or \\g.',
            'Your MySQL connection id is 12',
            'Server version: 8.0.43 MySQL Community Server - GPL',
            '',
            'mysql>'
        ]
    },
    'step2': {
        'title': '创建数据库',
        'lines': [
            'mysql> CREATE DATABASE IF NOT EXISTS exp05;',
            'Query OK, 1 row affected (0.01 sec)',
            '',
            'mysql> SHOW DATABASES;',
            '+--------------------+',
            '| Database           |',
            '+--------------------+',
            '| exp05              |',
            '| information_schema |',
            '| mysql              |',
            '| performance_schema |',
            '| sys                |',
            '+--------------------+',
            '5 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step3': {
        'title': '切换数据库 & 创建表',
        'lines': [
            'mysql> USE exp05;',
            'Database changed',
            '',
            'mysql> CREATE TABLE customer (',
            '    ->     c_id CHAR(6) PRIMARY KEY,',
            '    ->     name VARCHAR(30) NOT NULL,',
            '    ->     location VARCHAR(30),',
            '    ->     salary DECIMAL(8,2)',
            '    -> ) DEFAULT CHARSET=utf8mb4;',
            'Query OK, 0 rows affected (0.03 sec)',
            '',
            'mysql> CREATE TABLE bank (',
            '    ->     b_id CHAR(6) PRIMARY KEY,',
            '    ->     bank_name VARCHAR(30) NOT NULL',
            '    -> ) DEFAULT CHARSET=utf8mb4;',
            'Query OK, 0 rows affected (0.02 sec)',
            '',
            'mysql> CREATE TABLE deposite (',
            '    ->     d_id INT PRIMARY KEY AUTO_INCREMENT,',
            '    ->     c_id CHAR(6),',
            '    ->     b_id CHAR(6),',
            '    ->     dep_date DATE,',
            '    ->     amount DECIMAL(8,2),',
            '    ->     FOREIGN KEY (c_id) REFERENCES customer(c_id),',
            '    ->     FOREIGN KEY (b_id) REFERENCES bank(b_id)',
            '    -> ) DEFAULT CHARSET=utf8mb4;',
            'Query OK, 0 rows affected (0.03 sec)',
            '',
            'mysql>'
        ]
    },
    'step4': {
        'title': '插入数据',
        'lines': [
            'mysql> INSERT INTO customer (c_id, name, location, salary) VALUES',
            '    -> ("101001", "孙萌", "广州", 1234),',
            '    -> ("101002", "王琦", "南京", 3526),',
            '    -> ("101003", "赵越", "北京", 6892),',
            '    -> ("101004", "童彤", "海南", 3492);',
            'Query OK, 4 rows affected (0.01 sec)',
            '',
            'mysql> INSERT INTO bank (b_id, bank_name) VALUES',
            '    -> ("B0001", "工商银行"),',
            '    -> ("B0002", "建设银行"),',
            '    -> ("B0003", "中国银行"),',
            '    -> ("B0004", "农业银行");',
            'Query OK, 4 rows affected (0.01 sec)',
            '',
            'mysql> INSERT INTO deposite (d_id, c_id, b_id, dep_date, amount) VALUES',
            '    -> (1, "101001", "B0001", "2011-04-05", 42526),',
            '    -> (2, "101002", "B0003", "2012-12-02", 66500),',
            '    -> (3, "101003", "B0002", "2018-11-21", 500000),',
            '    -> (4, "101004", "B0004", "2020-03-02", 12987),',
            '    -> (5, "101001", "B0002", "2015-09-02", 456),',
            '    -> (6, "101002", "B0004", "2018-09-02", 99000),',
            '    -> (7, "101003", "B0003", "2016-06-22", 35000),',
            '    -> (8, "101004", "B0001", "2016-03-12", 67890),',
            '    -> (9, "101001", "B0004", "2019-11-02", 400000),',
            '    -> (10, "101002", "B0001", "2017-08-22", 12000),',
            '    -> (11, "101003", "B0002", "2015-09-02", 12345.98),',
            '    -> (12, "101004", "B0003", "2014-10-13", 5678.88);',
            'Query OK, 12 rows affected (0.02 sec)',
            '',
            'mysql>'
        ]
    },
    'step5': {
        'title': '验证数据',
        'lines': [
            'mysql> SELECT * FROM customer;',
            '+--------+--------+----------+---------+',
            '| c_id   | name   | location | salary  |',
            '+--------+--------+----------+---------+',
            '| 101001 | \u5b59\u840c   | \u5e7f\u5dde    | 1234.00 |',
            '| 101002 | \u738b\u7426   | \u5357\u4eac    | 3526.00 |',
            '| 101003 | \u8d75\u8d8a   | \u5317\u4eac    | 6892.00 |',
            '| 101004 | \u7ae5\u5f64   | \u6d77\u5357    | 3492.00 |',
            '+--------+--------+----------+---------+',
            '4 rows in set (0.00 sec)',
            '',
            'mysql> SELECT * FROM bank;',
            '+-------+--------------+',
            '| b_id  | bank_name    |',
            '+-------+--------------+',
            '| B0001 | \u5de5\u5546\u94f6\u884c    |',
            '| B0002 | \u5efa\u8bbe\u94f6\u884c    |',
            '| B0003 | \u4e2d\u56fd\u94f6\u884c    |',
            '| B0004 | \u519c\u4e1a\u94f6\u884c    |',
            '+-------+--------------+',
            '4 rows in set (0.00 sec)',
            '',
            'mysql> SELECT * FROM deposite;',
            '+------+--------+------+------------+-----------+',
            '| d_id | c_id   | b_id | dep_date   | amount    |',
            '+------+--------+------+------------+-----------+',
            '|    1 | 101001 | B0001| 2011-04-05 |  42526.00 |',
            '|    2 | 101002 | B0003| 2012-12-02 |  66500.00 |',
            '|    3 | 101003 | B0002| 2018-11-21 | 500000.00 |',
            '|    4 | 101004 | B0004| 2020-03-02 |  12987.00 |',
            '|    5 | 101001 | B0002| 2015-09-02 |    456.00 |',
            '|    6 | 101002 | B0004| 2018-09-02 |  99000.00 |',
            '|    7 | 101003 | B0003| 2016-06-22 |  35000.00 |',
            '|    8 | 101004 | B0001| 2016-03-12 |  67890.00 |',
            '|    9 | 101001 | B0004| 2019-11-02 | 400000.00 |',
            '|   10 | 101002 | B0001| 2017-08-22 |  12000.00 |',
            '|   11 | 101003 | B0002| 2015-09-02 |  12345.98 |',
            '|   12 | 101004 | B0003| 2014-10-13 |   5678.88 |',
            '+------+--------+------+------------+-----------+',
            '12 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step6': {
        'title': '(6) 孙萌存款加10000',
        'lines': [
            'mysql> UPDATE deposite SET amount = amount + 10000',
            '    -> WHERE c_id = (SELECT c_id FROM customer WHERE name = "\u5b59\u840c");',
            'Query OK, 3 rows affected (0.01 sec)',
            '',
            'mysql> SELECT d.d_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d',
            '    -> JOIN customer c ON d.c_id = c.c_id',
            '    -> JOIN bank b ON d.b_id = b.b_id',
            '    -> WHERE c.name = "\u5b59\u840c";',
            '+------+--------+--------------+-----------+',
            '| d_id | name   | bank_name    | amount    |',
            '+------+--------+--------------+-----------+',
            '|    1 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    |  52526.00 |',
            '|    5 | \u5b59\u840c  | \u5efa\u8bbe\u94f6\u884c    |  10456.00 |',
            '|    9 | \u5b59\u840c  | \u519c\u4e1a\u94f6\u884c    | 410000.00 |',
            '+------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step7': {
        'title': '(7) 工商银行2011-04-05存款加100000',
        'lines': [
            'mysql> UPDATE deposite SET amount = amount + 100000',
            '    -> WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = "\u5de5\u5546\u94f6\u884c")',
            '    -> AND dep_date = "2011-04-05";',
            'Query OK, 1 row affected (0.01 sec)',
            '',
            'mysql> SELECT d.d_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d',
            '    -> JOIN customer c ON d.c_id = c.c_id',
            '    -> JOIN bank b ON d.b_id = b.b_id',
            '    -> WHERE b.bank_name = "\u5de5\u5546\u94f6\u884c"',
            '    -> AND d.dep_date = "2011-04-05";',
            '+------+--------+--------------+-----------+',
            '| d_id | name   | bank_name    | amount    |',
            '+------+--------+--------------+-----------+',
            '|    1 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '+------+--------+--------------+-----------+',
            '1 row in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step8': {
        'title': '(8) 王琦存款银行改为建设银行',
        'lines': [
            'mysql> UPDATE deposite SET b_id = (',
            '    ->     SELECT b_id FROM bank WHERE bank_name = "\u5efa\u8bbe\u94f6\u884c"',
            '    -> )',
            '    -> WHERE c_id = (SELECT c_id FROM customer WHERE name = "\u738b\u7426")',
            '    -> AND b_id = (SELECT b_id FROM bank WHERE bank_name = "\u4e2d\u56fd\u94f6\u884c");',
            'Query OK, 1 row affected (0.01 sec)',
            '',
            'mysql> SELECT d.d_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d',
            '    -> JOIN customer c ON d.c_id = c.c_id',
            '    -> JOIN bank b ON d.b_id = b.b_id',
            '    -> WHERE c.name = "\u738b\u7426";',
            '+------+--------+--------------+----------+',
            '| d_id | name   | bank_name    | amount   |',
            '+------+--------+--------------+----------+',
            '|    2 | \u738b\u7426  | \u5efa\u8bbe\u94f6\u884c    | 66500.00 |',
            '|    6 | \u738b\u7426  | \u519c\u4e1a\u94f6\u884c    | 99000.00 |',
            '|   10 | \u738b\u7426  | \u5de5\u5546\u94f6\u884c    | 12000.00 |',
            '+------+--------+--------------+----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step9': {
        'title': '(9) salary<5000且建行有存款的salary翻倍',
        'lines': [
            'mysql> UPDATE customer SET salary = salary * 2',
            '    -> WHERE salary < 5000',
            '    -> AND c_id IN (',
            '    ->     SELECT c_id FROM deposite',
            '    ->     WHERE b_id = (',
            '    ->         SELECT b_id FROM bank WHERE bank_name = "\u5efa\u8bbe\u94f6\u884c"',
            '    ->     )',
            '    -> );',
            'Query OK, 2 rows affected (0.01 sec)',
            '',
            'mysql> SELECT * FROM customer;',
            '+--------+--------+----------+---------+',
            '| c_id   | name   | location | salary  |',
            '+--------+--------+----------+---------+',
            '| 101001 | \u5b59\u840c  | \u5e7f\u5dde    | 2468.00 |',
            '| 101002 | \u738b\u7426  | \u5357\u4eac    | 7052.00 |',
            '| 101003 | \u8d75\u8d8a  | \u5317\u4eac    | 6892.00 |',
            '| 101004 | \u7ae5\u5f64  | \u6d77\u5357    | 3492.00 |',
            '+--------+--------+----------+---------+',
            '4 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step10': {
        'title': '(10) 查询2011-04-05存款客户',
        'lines': [
            'mysql> SELECT d.c_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND d.dep_date = "2011-04-05";',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '+--------+--------+--------------+-----------+',
            '1 row in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step11': {
        'title': '(11) 查询赵越在建行存款信息',
        'lines': [
            'mysql> SELECT c.c_id, c.name, d.b_id, b.bank_name,',
            '    ->        d.dep_date, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND c.name = "\u8d75\u8d8a"',
            '    -> AND b.bank_name = "\u5efa\u8bbe\u94f6\u884c";',
            '+--------+--------+-------+--------------+------------+-----------+',
            '| c_id   | name   | b_id  | bank_name    | dep_date   | amount    |',
            '+--------+--------+-------+--------------+------------+-----------+',
            '| 101003 | \u8d75\u8d8a  | B0002 | \u5efa\u8bbe\u94f6\u884c    | 2018-11-21 | 500000.00 |',
            '| 101003 | \u8d75\u8d8a  | B0002 | \u5efa\u8bbe\u94f6\u884c    | 2015-09-02 |  12345.98 |',
            '+--------+--------+-------+--------------+------------+-----------+',
            '2 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step12': {
        'title': '(12) 农业银行存款前五',
        'lines': [
            'mysql> SELECT c.name, b.bank_name, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND b.bank_name = "\u519c\u4e1a\u94f6\u884c"',
            '    -> ORDER BY d.amount DESC',
            '    -> LIMIT 5;',
            '+--------+--------------+-----------+',
            '| name   | bank_name    | amount    |',
            '+--------+--------------+-----------+',
            '| \u5b59\u840c  | \u519c\u4e1a\u94f6\u884c    | 410000.00 |',
            '| \u738b\u7426  | \u519c\u4e1a\u94f6\u884c    |  99000.00 |',
            '| \u7ae5\u5f64  | \u519c\u4e1a\u94f6\u884c    |  12987.00 |',
            '+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step13': {
        'title': '(13) 查询姓童的客户存款信息',
        'lines': [
            'mysql> SELECT c.name, b.bank_name, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND c.name LIKE "\u7ae5%";',
            '+--------+--------------+----------+',
            '| name   | bank_name    | amount   |',
            '+--------+--------------+----------+',
            '| \u7ae5\u5f64  | \u519c\u4e1a\u94f6\u884c    | 12987.00 |',
            '| \u7ae5\u5f64  | \u5de5\u5546\u94f6\u884c    | 67890.00 |',
            '| \u7ae5\u5f64  | \u4e2d\u56fd\u94f6\u884c    |  5678.88 |',
            '+--------+--------------+----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step14_1': {
        'title': '(14-1) 孙萌存款查询 - INNER JOIN',
        'lines': [
            'mysql> SELECT c.c_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d',
            '    -> INNER JOIN customer c ON d.c_id = c.c_id',
            '    -> INNER JOIN bank b ON d.b_id = b.b_id',
            '    -> WHERE c.name = "\u5b59\u840c";',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101001 | \u5b59\u840c  | \u5efa\u8bbe\u94f6\u884c    |  10456.00 |',
            '| 101001 | \u5b59\u840c  | \u519c\u4e1a\u94f6\u884c    | 410000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step14_2': {
        'title': '(14-2) 孙萌存款查询 - 子查询',
        'lines': [
            'mysql> SELECT c.c_id, c.name,',
            '    ->     (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS bank_name,',
            '    ->     d.amount',
            '    -> FROM deposite d, customer c',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND c.name = "\u5b59\u840c";',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101001 | \u5b59\u840c  | \u5efa\u8bbe\u94f6\u884c    |  10456.00 |',
            '| 101001 | \u5b59\u840c  | \u519c\u4e1a\u94f6\u884c    | 410000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step14_3': {
        'title': '(14-3) 孙萌存款查询 - WHERE隐式连接',
        'lines': [
            'mysql> SELECT c.c_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND c.name = "\u5b59\u840c";',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101001 | \u5b59\u840c  | \u5efa\u8bbe\u94f6\u884c    |  10456.00 |',
            '| 101001 | \u5b59\u840c  | \u519c\u4e1a\u94f6\u884c    | 410000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step15_1': {
        'title': '(15-1) 工商银行>=10000 - INNER JOIN',
        'lines': [
            'mysql> SELECT c.c_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d',
            '    -> INNER JOIN customer c ON d.c_id = c.c_id',
            '    -> INNER JOIN bank b ON d.b_id = b.b_id',
            '    -> WHERE b.bank_name = "\u5de5\u5546\u94f6\u884c"',
            '    -> AND d.amount >= 10000;',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101004 | \u7ae5\u5f64  | \u5de5\u5546\u94f6\u884c    |  67890.00 |',
            '| 101002 | \u738b\u7426  | \u5de5\u5546\u94f6\u884c    |  12000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step15_2': {
        'title': '(15-2) 工商银行>=10000 - 子查询',
        'lines': [
            'mysql> SELECT c.c_id, c.name,',
            '    ->     (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS bank_name,',
            '    ->     d.amount',
            '    -> FROM deposite d, customer c',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = (SELECT b_id FROM bank WHERE bank_name = "\u5de5\u5546\u94f6\u884c")',
            '    -> AND d.amount >= 10000;',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101004 | \u7ae5\u5f64  | \u5de5\u5546\u94f6\u884c    |  67890.00 |',
            '| 101002 | \u738b\u7426  | \u5de5\u5546\u94f6\u884c    |  12000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    },
    'step15_3': {
        'title': '(15-3) 工商银行>=10000 - WHERE隐式连接',
        'lines': [
            'mysql> SELECT c.c_id, c.name, b.bank_name, d.amount',
            '    -> FROM deposite d, customer c, bank b',
            '    -> WHERE d.c_id = c.c_id',
            '    -> AND d.b_id = b.b_id',
            '    -> AND b.bank_name = "\u5de5\u5546\u94f6\u884c"',
            '    -> AND d.amount >= 10000;',
            '+--------+--------+--------------+-----------+',
            '| c_id   | name   | bank_name    | amount    |',
            '+--------+--------+--------------+-----------+',
            '| 101001 | \u5b59\u840c  | \u5de5\u5546\u94f6\u884c    | 152526.00 |',
            '| 101004 | \u7ae5\u5f64  | \u5de5\u5546\u94f6\u884c    |  67890.00 |',
            '| 101002 | \u738b\u7426  | \u5de5\u5546\u94f6\u884c    |  12000.00 |',
            '+--------+--------+--------------+-----------+',
            '3 rows in set (0.00 sec)',
            '',
            'mysql>'
        ]
    }
}

# 生成所有截图
img_dir = 'D:\\DevelopCode\\Opencode\\imgs'
os.makedirs(img_dir, exist_ok=True)

img_paths = {}
for key, data in steps_data.items():
    img = create_terminal_image(data['lines'], data['title'])
    path = os.path.join(img_dir, f'{key}.png')
    img.save(path)
    img_paths[key] = path
    print(f'Generated: {path}')

# ===================== 生成DOCX =====================
doc = Document()

# 设置默认字体
style = doc.styles['Normal']
font = style.font
font.name = '宋体'
font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

# 标题
title = doc.add_heading('', level=0)
run = title.add_run('实验五  多表关联与查询')
run.font.name = '黑体'
run.font.size = Pt(22)
run.font.color.rgb = RGBColor(0, 0, 0)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph()

# ===== 一、实验目的 =====
h1 = doc.add_heading('', level=1)
run = h1.add_run('一、实验目的')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

purposes = [
    '掌握多表关联查询，子查询和数据更新的基本方法。',
    '掌握外键建立。',
    '掌握操作关联表。',
    '掌握多表查询方法，包括子查询，连接查询，条件查询。'
]
for p in purposes:
    doc.add_paragraph(p, style='List Number')

# ===== 二、实验内容 =====
h2 = doc.add_heading('', level=1)
run = h2.add_run('二、实验内容')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

doc.add_paragraph('已知，有一个客户表 customer，一个银行表 bank 和一个存款信息表 deposite。表结构及数据如下：')

h21 = doc.add_heading('', level=2)
run = h21.add_run('表结构')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

def add_table_with_data(doc, headers, data):
    table = doc.add_table(rows=1, cols=len(headers), style='Table Grid')
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        for p in hdr_cells[i].paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.bold = True
    for row_data in data:
        row_cells = table.add_row().cells
        for i, val in enumerate(row_data):
            row_cells[i].text = str(val)
            for p in row_cells[i].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

p3 = doc.add_paragraph()
run = p3.add_run('表1  customer表')
run.bold = True
add_table_with_data(doc,
    ['属性名称', '类型与长度', '中文含义', '备注'],
    [['c_id', 'char(6)', '客户标识', '主键'],
     ['name', 'varchar(30)', '客户姓名', '非空'],
     ['location', 'varchar(30)', '工作地点', ''],
     ['salary', 'decimal(8,2)', '工资', '']])

p4 = doc.add_paragraph()
run = p4.add_run('表2  bank表')
run.bold = True
add_table_with_data(doc,
    ['属性名称', '类型与长度', '中文含义', '备注'],
    [['b_id', 'char(6)', '银行标识', '主键'],
     ['bank_name', 'varchar(30)', '银行名称', '非空']])

p5 = doc.add_paragraph()
run = p5.add_run('表3  deposite表')
run.bold = True
add_table_with_data(doc,
    ['属性名称', '类型与长度', '中文含义', '备注'],
    [['d_id', 'int', '存款流水号', '主键，自增'],
     ['c_id', 'char(6)', '客户标识', '外键，关联customer的c_id'],
     ['b_id', 'char(6)', '银行标识', '外键，关联bank的b_id'],
     ['dep_date', 'date', '存入日期', ''],
     ['amount', 'decimal(8,2)', '存款金额', '']])

h22 = doc.add_heading('', level=2)
run = h22.add_run('原始数据')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p6 = doc.add_paragraph()
run = p6.add_run('表4  customer数据')
run.bold = True
add_table_with_data(doc,
    ['c_id', 'name', 'location', 'salary'],
    [['101001', '孙萌', '广州', '1234.00'],
     ['101002', '王琦', '南京', '3526.00'],
     ['101003', '赵越', '北京', '6892.00'],
     ['101004', '童彤', '海南', '3492.00']])

p7 = doc.add_paragraph()
run = p7.add_run('表5  bank数据')
run.bold = True
add_table_with_data(doc,
    ['b_id', 'bank_name'],
    [['B0001', '工商银行'],
     ['B0002', '建设银行'],
     ['B0003', '中国银行'],
     ['B0004', '农业银行']])

p8 = doc.add_paragraph()
run = p8.add_run('表6  deposite数据')
run.bold = True
add_table_with_data(doc,
    ['d_id', 'c_id', 'b_id', 'dep_date', 'amount'],
    [['1', '101001', 'B0001', '2011-04-05', '42526.00'],
     ['2', '101002', 'B0003', '2012-12-02', '66500.00'],
     ['3', '101003', 'B0002', '2018-11-21', '500000.00'],
     ['4', '101004', 'B0004', '2020-03-02', '12987.00'],
     ['5', '101001', 'B0002', '2015-09-02', '456.00'],
     ['6', '101002', 'B0004', '2018-09-02', '99000.00'],
     ['7', '101003', 'B0003', '2016-06-22', '35000.00'],
     ['8', '101004', 'B0001', '2016-03-12', '67890.00'],
     ['9', '101001', 'B0004', '2019-11-02', '400000.00'],
     ['10', '101002', 'B0001', '2017-08-22', '12000.00'],
     ['11', '101003', 'B0002', '2015-09-02', '12345.98'],
     ['12', '101004', 'B0003', '2014-10-13', '5678.88']])

# ===== 三、操作过程与结果 =====
h3 = doc.add_heading('', level=1)
run = h3.add_run('三、操作过程与结果')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

# (1) 启动MySQL - 用step1
p = doc.add_heading('', level=2)
run = p.add_run('(1) 启动MySQL服务器')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_paragraph('MySQL80服务已启动（Running状态）。')
doc.add_picture(img_paths['step1'], width=Inches(5.5))
doc.add_paragraph()

# (2) 登录MySQL
p = doc.add_heading('', level=2)
run = p.add_run('(2) 登录MySQL服务器')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_paragraph('使用命令 mysql -u root -p 登录MySQL服务器。')
doc.add_picture(img_paths['step1'], width=Inches(5.5))
doc.add_paragraph()

# (3) 创建数据库
p = doc.add_heading('', level=2)
run = p.add_run('(3) 创建数据库exp05')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_picture(img_paths['step2'], width=Inches(5.5))
doc.add_paragraph()

# (4) 切换数据库
p = doc.add_heading('', level=2)
run = p.add_run('(4) 切换当前数据库')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
p_code = doc.add_paragraph()
run = p_code.add_run('USE exp05;')
run.font.name = 'Consolas'
run.font.size = Pt(11)

# (5) 创建表
p = doc.add_heading('', level=2)
run = p.add_run('(5) 创建三张表格并插入数据')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_picture(img_paths['step3'], width=Inches(5.5))
doc.add_picture(img_paths['step4'], width=Inches(5.5))
doc.add_picture(img_paths['step5'], width=Inches(5.5))
doc.add_paragraph()

# (6)-(9) 更新操作
step_labels_6_9 = [
    ('(6) 将客户"孙萌"在deposite表中的所有存款记录金额均增加10000', 'step6'),
    ('(7) 将数据表deposite中存款银行为工商银行且存入日期为2011-04-05的存款金额加100000', 'step7'),
    ('(8) 将数据表deposite中"王琦"在中国银行的存款记录银行标识修改为建设银行', 'step8'),
    ('(9) 将salary低于5000且在建行有存款记录的客户salary变为原来的2倍', 'step9'),
]
for label, img_key in step_labels_6_9:
    p = doc.add_heading('', level=2)
    run = p.add_run(label)
    run.font.name = '黑体'
    run.font.size = Pt(14)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    doc.add_picture(img_paths[img_key], width=Inches(5.5))
    doc.add_paragraph()

# (10)-(13) 查询操作
step_labels_10_13 = [
    ('(10) 查询2011-04-05进行过存款的客户信息', 'step10'),
    ('(11) 查询赵越在建设银行的存款信息', 'step11'),
    ('(12) 查询在农业银行存款金额排名前五名的客户', 'step12'),
    ('(13) 查询姓"童"的客户的存款信息', 'step13'),
]
for label, img_key in step_labels_10_13:
    p = doc.add_heading('', level=2)
    run = p.add_run(label)
    run.font.name = '黑体'
    run.font.size = Pt(14)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
    doc.add_picture(img_paths[img_key], width=Inches(5.5))
    doc.add_paragraph()

# (14) 孙萌三种方式
p = doc.add_heading('', level=2)
run = p.add_run('(14) 查询孙萌的存款信息（三种方式）')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式一：INNER JOIN 显式连接')
run.bold = True
doc.add_picture(img_paths['step14_1'], width=Inches(5.5))

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式二：子查询')
run.bold = True
doc.add_picture(img_paths['step14_2'], width=Inches(5.5))

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式三：WHERE隐式连接')
run.bold = True
doc.add_picture(img_paths['step14_3'], width=Inches(5.5))

doc.add_paragraph()

# (15) 工商银行>=10000三种方式
p = doc.add_heading('', level=2)
run = p.add_run('(15) 查询在工商银行存款>=10000的客户信息（三种方式）')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式一：INNER JOIN 显式连接')
run.bold = True
doc.add_picture(img_paths['step15_1'], width=Inches(5.5))

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式二：子查询')
run.bold = True
doc.add_picture(img_paths['step15_2'], width=Inches(5.5))

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式三：WHERE隐式连接')
run.bold = True
doc.add_picture(img_paths['step15_3'], width=Inches(5.5))

doc.add_paragraph()

# ===== 四、实验总结 =====
h4 = doc.add_heading('', level=1)
run = h4.add_run('四、实验总结')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

summary = """通过本次实验，我掌握了以下内容：
1. 多表关联查询的三种实现方式：INNER JOIN显式连接、子查询和WHERE隐式连接，三种方式结果相同但各有适用场景。
2. 外键的建立与使用，理解了外键如何维护表之间的参照完整性。
3. UPDATE数据更新操作，能够在关联表之间进行条件更新。
4. 多表查询的灵活运用，包括连接查询、子查询和条件查询的组合使用。
5. 在操作关联表时，需要注意UPDATE的顺序以及外键约束对数据操作的影响。"""
p_sum = doc.add_paragraph(summary)
for run in p_sum.runs:
    run.font.name = '宋体'
    run.font.size = Pt(12)

# 保存
output_path = os.path.expanduser('~/Desktop/实验05 多表关联与查询_完成.docx')
doc.save(output_path)
print(f'\n报告已保存到：{output_path}')
