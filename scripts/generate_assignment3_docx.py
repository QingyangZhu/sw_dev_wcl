from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "202524131154_朱清杨" / "作业3_MongoDB学生信息管理系统" / "2_作业文档说明"
OUT = BASE / "作业3_MongoDB学生信息管理系统报告.docx"


def set_font(run, name="宋体", size=11, bold=False):
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def heading(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        set_font(run, "黑体", 14 if level == 1 else 12, True)
        run.font.color.rgb = RGBColor(0, 0, 0)


def para(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    set_font(run)


def table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = "Table Grid"
    for i, header in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(header)
        set_font(run, size=10.5, bold=True)
        shade(cell, "D9EAF7")
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for row in rows:
        cells = t.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            set_font(run, size=10.5)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    doc.add_paragraph("")


doc = Document()
section = doc.sections[0]
section.top_margin = Cm(2.5)
section.bottom_margin = Cm(2.5)
section.left_margin = Cm(2.8)
section.right_margin = Cm(2.8)
doc.styles["Normal"].font.name = "宋体"
doc.styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
doc.styles["Normal"].font.size = Pt(11)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(80)
run = p.add_run("软件开发案例课程作业")
set_font(run, "黑体", 24, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(45)
run = p.add_run("作业3：MongoDB数据库编程应用案例")
set_font(run, "黑体", 18, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
run = p.add_run("科研团队学生信息管理系统")
set_font(run, "黑体", 16, True)

for item in ["学生姓名：朱清杨", "学号：202524131154", "班级：25级软件工程1班", "指导教师：王成良", "完成日期：2026年6月"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(item)
    set_font(run, size=14)

doc.add_page_break()

heading(doc, "摘要")
para(doc, "本作业基于 Java Spring Boot 和 MongoDB 设计并实现了一个科研团队学生信息管理系统。系统以研究生科研团队为业务场景，围绕学生基本信息、研究方向、导师、课题项目和学分状态等数据，实现学生信息的新增、查询、修改和删除功能。系统采用 Spring Data MongoDB 访问 MongoDB 数据库，前端页面使用 Thymeleaf 和 CSS 实现，界面简洁美观，功能完整，能够作为 NoSQL 数据库编程技术的课程案例。")
para(doc, "关键词：MongoDB；Spring Boot；NoSQL；学生信息管理；CRUD")

heading(doc, "1 开发背景")
para(doc, "MongoDB 是典型的文档型 NoSQL 数据库，适合保存结构灵活、字段可能持续扩展的数据。对于科研团队学生档案而言，除基础的学号、姓名、班级外，还可能包含研究方向、课题项目、导师、科研状态等信息，数据结构比传统固定表格更灵活。因此，本作业选择 MongoDB 作为数据存储，并通过 Java Web 系统完成数据库编程应用。")

heading(doc, "2 系统目标")
for item in ["掌握 MongoDB 的安装、启动和基本使用方式。", "使用 Java 语言开发基于 MongoDB 的 Web 应用系统。", "实现学生信息的增删改查。", "提供美观、可操作的用户界面。", "提供必要的作业报告和安装部署说明。"]:
    para(doc, item)

heading(doc, "3 技术架构")
table(doc, ["层次", "技术", "说明"], [
    ("表现层", "Thymeleaf + CSS", "学生列表、搜索、新增、编辑页面"),
    ("控制层", "Spring MVC Controller", "处理页面请求和表单提交"),
    ("业务层", "StudentService", "封装查询、新增、修改、删除逻辑"),
    ("数据访问层", "Spring Data MongoDB", "通过 Repository 操作 MongoDB"),
    ("数据库", "MongoDB", "保存 students 文档集合"),
])

heading(doc, "4 MongoDB集合设计")
table(doc, ["字段", "类型", "说明"], [
    ("_id", "ObjectId", "MongoDB文档主键"),
    ("studentNo", "String", "学号，唯一索引"),
    ("name", "String", "姓名"),
    ("className", "String", "班级"),
    ("researchDirection", "String", "研究方向"),
    ("credits", "Integer", "已修学分"),
    ("email", "String", "邮箱"),
    ("phone", "String", "手机号"),
    ("advisor", "String", "导师"),
    ("project", "String", "课题项目"),
    ("joinedAt", "Date", "入学日期"),
    ("status", "String", "学籍或科研状态"),
])

heading(doc, "5 功能实现")
for item in [
    "学生列表与查询：系统首页展示学生信息列表，并提供关键词查询功能。用户可以按姓名、学号或研究方向搜索学生。",
    "新增学生：用户点击新增学生按钮进入表单页面，填写学生信息后提交，系统将数据保存到 MongoDB 的 students 集合。",
    "修改学生：用户在列表中点击编辑按钮进入编辑页面。系统读取原有 MongoDB 文档并回显，修改后保存。",
    "删除学生：用户在列表中点击删除按钮，确认后系统根据 MongoDB 文档ID删除学生记录。",
    "示例数据初始化：系统首次启动时，如果 students 集合为空，会自动插入4条科研团队学生样例数据。",
]:
    para(doc, item)

heading(doc, "6 运行测试")
table(doc, ["项目", "版本"], [
    ("JDK", "17"),
    ("Maven", "3.9.2"),
    ("MongoDB", "4.4.29"),
    ("Spring Boot", "3.3.7"),
])
table(doc, ["测试项", "测试结果"], [
    ("首页访问", "通过"),
    ("学生列表展示", "通过"),
    ("关键词查询", "通过"),
    ("新增学生", "通过"),
    ("修改学生", "通过"),
    ("删除学生", "通过"),
    ("MongoDB数据持久化", "通过"),
])

heading(doc, "7 安装运行")
para(doc, "启动 MongoDB：在项目根目录执行 powershell -ExecutionPolicy Bypass -File scripts\\start-mongodb-local.ps1。")
para(doc, "进入系统源码目录：202524131154_朱清杨/作业3_MongoDB学生信息管理系统/1_源代码/mongodb-student-system。")
para(doc, "启动系统：执行 mvn spring-boot:run。访问地址为 http://localhost:8083。")

heading(doc, "8 总结")
para(doc, "本系统完成了基于 MongoDB 的数据库编程应用案例，使用 Java Spring Boot 实现了学生信息的增删改查，并提供了可视化 Web 界面。通过本作业，可以掌握 MongoDB 文档数据库的基本使用方式、Spring Data MongoDB 的开发模式，以及 NoSQL 数据库在实际业务系统中的应用方法。")

doc.save(OUT)
print(OUT)
