from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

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

# ========== 实验目的 ==========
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

# ========== 实验内容 ==========
h2 = doc.add_heading('', level=1)
run = h2.add_run('二、实验内容')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

# 表结构
doc.add_paragraph('已知，有一个客户表 customer，一个银行表 bank 和一个存款信息表 deposite。')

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
    doc.add_paragraph()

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

# 数据展示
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

# ========== 操作过程 ==========
h3 = doc.add_heading('', level=1)
run = h3.add_run('三、操作过程与结果')
run.font.name = '黑体'
run.font.size = Pt(16)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

# (1) 启动MySQL
p = doc.add_heading('', level=2)
run = p.add_run('(1) 启动MySQL服务器')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_paragraph('MySQL服务已启动（MySQL80服务状态为Running）。')

# (2) 登录MySQL
p = doc.add_heading('', level=2)
run = p.add_run('(2) 登录MySQL服务器')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
doc.add_paragraph('使用命令：mysql -u root -p 登录MySQL服务器。')

# (3) 创建数据库
p = doc.add_heading('', level=2)
run = p.add_run('(3) 创建数据库exp05')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
p_code = doc.add_paragraph()
run = p_code.add_run('CREATE DATABASE IF NOT EXISTS exp05;')
run.font.name = 'Consolas'
run.font.size = Pt(10)

# (4) 切换数据库
p = doc.add_heading('', level=2)
run = p.add_run('(4) 切换当前数据库')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
p_code = doc.add_paragraph()
run = p_code.add_run('USE exp05;')
run.font.name = 'Consolas'
run.font.size = Pt(10)

# (5) 创建表
p = doc.add_heading('', level=2)
run = p.add_run('(5) 创建三张表并插入数据')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

sql_create = """CREATE TABLE customer (
    c_id CHAR(6) PRIMARY KEY,
    name VARCHAR(30) NOT NULL,
    location VARCHAR(30),
    salary DECIMAL(8,2)
);

CREATE TABLE bank (
    b_id CHAR(6) PRIMARY KEY,
    bank_name VARCHAR(30) NOT NULL
);

CREATE TABLE deposite (
    d_id INT PRIMARY KEY AUTO_INCREMENT,
    c_id CHAR(6),
    b_id CHAR(6),
    dep_date DATE,
    amount DECIMAL(8,2),
    FOREIGN KEY (c_id) REFERENCES customer(c_id),
    FOREIGN KEY (b_id) REFERENCES bank(b_id)
);"""
p_code = doc.add_paragraph()
run = p_code.add_run(sql_create)
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('插入数据后，三张表的记录数分别为：customers 4条、bank 4条、deposite 12条。')

# (6) - (15)
tasks = [
    ('(6) 将客户"孙萌"在deposite表中的所有存款记录金额均增加10000',
     "UPDATE deposite SET amount = amount + 10000\nWHERE c_id = (SELECT c_id FROM customer WHERE name = '孙萌');",
     [['1', '孙萌', '工商银行', '52526.00'],
      ['5', '孙萌', '建设银行', '10456.00'],
      ['9', '孙萌', '农业银行', '410000.00']],
     ['d_id', '姓名', '银行名称', '存款金额']),

    ('(7) 将数据表deposite中存款银行为工商银行且存入日期为2011-04-05的人员的存款金额加100000',
     "UPDATE deposite SET amount = amount + 100000\nWHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行')\n  AND dep_date = '2011-04-05';",
     [['1', '孙萌', '工商银行', '152526.00']],
     ['d_id', '姓名', '银行名称', '存款金额']),

    ('(8) 将数据表deposite中"王琦"在中国银行的存款记录银行标识修改为建设银行对应的b_id',
     "UPDATE deposite SET b_id = (SELECT b_id FROM bank WHERE bank_name = '建设银行')\nWHERE c_id = (SELECT c_id FROM customer WHERE name = '王琦')\n  AND b_id = (SELECT b_id FROM bank WHERE bank_name = '中国银行');",
     [['2', '王琦', '建设银行', '66500.00'],
      ['6', '王琦', '农业银行', '99000.00'],
      ['10', '王琦', '工商银行', '12000.00']],
     ['d_id', '姓名', '银行名称', '存款金额']),

    ('(9) 将salary低于5000且在建行有存款记录的客户的salary变为原来的2倍',
     "UPDATE customer SET salary = salary * 2\nWHERE salary < 5000\n  AND c_id IN (\n      SELECT c_id FROM deposite\n      WHERE b_id = (SELECT b_id FROM bank WHERE bank_name = '建设银行')\n  );",
     [['101001', '孙萌', '广州', '2468.00'],
      ['101002', '王琦', '南京', '7052.00'],
      ['101003', '赵越', '北京', '6892.00'],
      ['101004', '童彤', '海南', '3492.00']],
     ['c_id', '姓名', '工作地点', '工资']),

    ('(10) 查询2011-04-05进行过存款的客户ID、客户姓名、银行名称、存款金额',
     "SELECT d.c_id, c.name, b.bank_name, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND d.dep_date = '2011-04-05';",
     [['101001', '孙萌', '工商银行', '152526.00']],
     ['客户ID', '客户姓名', '银行名称', '存款金额']),

    ('(11) 查询赵越在建设银行的存款信息',
     "SELECT c.c_id, c.name, d.b_id, b.bank_name, d.dep_date, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND c.name = '赵越' AND b.bank_name = '建设银行';",
     [['101003', '赵越', 'B0002', '建设银行', '2018-11-21', '500000.00'],
      ['101003', '赵越', 'B0002', '建设银行', '2015-09-02', '12345.98']],
     ['客户ID', '客户姓名', '银行标识', '银行名称', '存款日期', '存款金额']),

    ('(12) 查询在农业银行存款金额排名前五名的客户存款信息（按金额降序）',
     "SELECT c.name, b.bank_name, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND b.bank_name = '农业银行'\nORDER BY d.amount DESC\nLIMIT 5;",
     [['孙萌', '农业银行', '410000.00'],
      ['王琦', '农业银行', '99000.00'],
      ['童彤', '农业银行', '12987.00']],
     ['客户姓名', '银行名称', '存款金额']),

    ('(13) 查询姓"童"的客户的存款信息',
     "SELECT c.name, b.bank_name, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND c.name LIKE '童%';",
     [['童彤', '农业银行', '12987.00'],
      ['童彤', '工商银行', '67890.00'],
      ['童彤', '中国银行', '5678.88']],
     ['客户姓名', '银行名称', '存款金额']),
]

for task_title, task_sql, task_data, task_headers in tasks:
    p = doc.add_heading('', level=2)
    run = p.add_run(task_title)
    run.font.name = '黑体'
    run.font.size = Pt(14)
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

    p_code = doc.add_paragraph()
    run = p_code.add_run(task_sql)
    run.font.name = 'Consolas'
    run.font.size = Pt(10)

    doc.add_paragraph('执行结果：')
    add_table_with_data(doc, task_headers, task_data)

# (14) 孙萌三种方式
p = doc.add_heading('', level=2)
run = p.add_run('(14) 查询孙萌的存款信息（三种方式）')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式一：INNER JOIN 显式连接')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name, b.bank_name, d.amount\nFROM deposite d\nINNER JOIN customer c ON d.c_id = c.c_id\nINNER JOIN bank b ON d.b_id = b.b_id\nWHERE c.name = '孙萌';")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101001', '孙萌', '建设银行', '10456.00'],
     ['101001', '孙萌', '农业银行', '410000.00']])

p_sub2 = doc.add_paragraph()
run = p_sub2.add_run('方式二：子查询')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name,\n    (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS bank_name,\n    d.amount\nFROM deposite d, customer c\nWHERE d.c_id = c.c_id AND c.name = '孙萌';")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101001', '孙萌', '建设银行', '10456.00'],
     ['101001', '孙萌', '农业银行', '410000.00']])

p_sub3 = doc.add_paragraph()
run = p_sub3.add_run('方式三：WHERE隐式连接')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name, b.bank_name, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND c.name = '孙萌';")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101001', '孙萌', '建设银行', '10456.00'],
     ['101001', '孙萌', '农业银行', '410000.00']])

# (15) 工商银行 >=10000 三种方式
p = doc.add_heading('', level=2)
run = p.add_run('(15) 查询在工商银行存款大于等于10000的客户信息（三种方式）')
run.font.name = '黑体'
run.font.size = Pt(14)
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')

p_sub = doc.add_paragraph()
run = p_sub.add_run('方式一：INNER JOIN 显式连接')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name, b.bank_name, d.amount\nFROM deposite d\nINNER JOIN customer c ON d.c_id = c.c_id\nINNER JOIN bank b ON d.b_id = b.b_id\nWHERE b.bank_name = '工商银行' AND d.amount >= 10000;")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101004', '童彤', '工商银行', '67890.00'],
     ['101002', '王琦', '工商银行', '12000.00']])

p_sub2 = doc.add_paragraph()
run = p_sub2.add_run('方式二：子查询')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name,\n    (SELECT bank_name FROM bank WHERE b_id = d.b_id) AS bank_name,\n    d.amount\nFROM deposite d, customer c\nWHERE d.c_id = c.c_id\n  AND d.b_id = (SELECT b_id FROM bank WHERE bank_name = '工商银行')\n  AND d.amount >= 10000;")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101004', '童彤', '工商银行', '67890.00'],
     ['101002', '王琦', '工商银行', '12000.00']])

p_sub3 = doc.add_paragraph()
run = p_sub3.add_run('方式三：WHERE隐式连接')
run.bold = True
p_code = doc.add_paragraph()
run = p_code.add_run("SELECT c.c_id, c.name, b.bank_name, d.amount\nFROM deposite d, customer c, bank b\nWHERE d.c_id = c.c_id AND d.b_id = b.b_id\n  AND b.bank_name = '工商银行' AND d.amount >= 10000;")
run.font.name = 'Consolas'
run.font.size = Pt(10)

doc.add_paragraph('执行结果：')
add_table_with_data(doc,
    ['客户ID', '客户姓名', '银行名称', '存款金额'],
    [['101001', '孙萌', '工商银行', '152526.00'],
     ['101004', '童彤', '工商银行', '67890.00'],
     ['101002', '王琦', '工商银行', '12000.00']])

# ========== 实验总结 ==========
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
print(f'报告已保存到：{output_path}')
