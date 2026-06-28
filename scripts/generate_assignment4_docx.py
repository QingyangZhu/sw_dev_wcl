from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "202524131154_朱清杨" / "作业4_通用语音查询系统" / "2_作业文档说明"
OUT = BASE / "作业4_通用语音查询系统报告.docx"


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
run = p.add_run("作业4：通用语音查询系统的设计与实现")
set_font(run, "黑体", 18, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
run = p.add_run("科研学生信息通用语音查询系统")
set_font(run, "黑体", 16, True)

for item in ["学生姓名：朱清杨", "学号：202524131154", "班级：25级软件工程1班", "指导教师：王成良", "完成日期：2026年6月"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(item)
    set_font(run, size=14)

doc.add_page_break()

heading(doc, "摘要")
para(doc, "本作业设计并实现了一个通用语音查询系统。系统使用浏览器 Web Speech API 完成语音转文本，后端使用 Node.js 和 Express 对识别文本进行分析，抽取姓名、学号、班级、导师、研究方向、状态、学分等关键词，并生成 SQL 风格的 WHERE 子句，最后在学生科研数据集中执行查询并展示结果。系统支持语音输入和文本输入两种方式，能够完整体现语音转文本、文本分析、关键词抽取、where 条件生成、数据查询的处理流程。")
para(doc, "关键词：语音查询；语音转文本；关键词抽取；WHERE子句；Node.js")

heading(doc, "1 开发背景")
para(doc, "传统信息查询系统通常依赖用户手工输入筛选条件。对于科研团队、教学管理和数据分析场景，用户可能更希望使用自然语言直接表达查询需求，例如“查询导师王成良的多Agent方向在读学生”。语音查询系统能够降低操作门槛，使用户通过说话完成条件查询，具有较好的实际应用价值。")

heading(doc, "2 系统目标")
for item in ["使用语音转文本 API 将语音转换为文本。", "对识别文本进行分析，抽取查询关键词。", "根据关键词形成 WHERE 子句查询条件。", "根据查询条件过滤学生科研数据。", "在页面展示识别文本、关键词、WHERE 子句和查询结果。"]:
    para(doc, item)

heading(doc, "3 技术架构")
table(doc, ["模块", "技术", "说明"], [
    ("前端", "HTML、CSS、JavaScript", "负责页面展示和用户交互"),
    ("语音识别", "Web Speech API", "将用户语音转换为中文文本"),
    ("后端", "Node.js、Express", "提供查询接口和静态资源服务"),
    ("查询引擎", "自定义解析模块", "抽取关键词、生成 WHERE 子句、过滤数据"),
    ("数据集", "内置学生科研数据", "可扩展为数据库查询"),
])

heading(doc, "4 功能流程")
for item in ["用户点击开始语音识别按钮。", "浏览器调用 Web Speech API 将语音转换为中文文本。", "前端将识别文本发送给后端 /api/query 接口。", "后端对文本进行标准化处理。", "后端抽取关键词和查询条件。", "系统生成 SQL 风格 WHERE 子句。", "查询引擎根据条件过滤学生数据。", "页面展示查询结果。"]:
    para(doc, item)

heading(doc, "5 文本分析规则")
table(doc, ["查询字段", "示例表达", "生成条件"], [
    ("学号", "学号202524131154", "学号 = '202524131154'"),
    ("姓名", "查询朱清杨", "姓名 = '朱清杨'"),
    ("班级", "25级软件工程1班", "班级 LIKE '%25级软件工程1班%'"),
    ("导师", "导师王成良", "导师 = '王成良'"),
    ("研究方向", "多Agent方向", "研究方向 LIKE '%多Agent%'"),
    ("状态", "在读学生", "状态 = '在读'"),
    ("学分", "学分大于30", "学分 > 30"),
    ("项目", "项目包含语音查询", "课题项目 LIKE '%语音查询%'"),
])

heading(doc, "6 WHERE 子句生成")
para(doc, "系统将抽取出的条件转换为 SQL 风格 WHERE 子句。例如输入“查询导师王成良的多Agent方向在读学生”，系统输出：导师 = '王成良' AND 状态 = '在读' AND 研究方向 LIKE '%多Agent%'。")

heading(doc, "7 测试用例")
table(doc, ["输入文本", "WHERE条件", "查询结果"], [
    ("查询导师王成良的多Agent方向在读学生", "导师 = '王成良' AND 状态 = '在读' AND 研究方向 LIKE '%多Agent%'", "朱清杨"),
    ("查询25级软件工程1班研究方向是MongoDB的学生", "班级 LIKE '%25级软件工程1班%' AND 研究方向 LIKE '%MongoDB%'", "周航"),
    ("查询学分大于30的在读学生", "状态 = '在读' AND 学分 > 30", "朱清杨、李文博、赵明"),
])

heading(doc, "8 安装运行")
para(doc, "进入源码目录：202524131154_朱清杨/作业4_通用语音查询系统/1_源代码/voice-query-system。")
para(doc, "执行 npm install 安装依赖，执行 npm start 启动系统。访问地址为 http://localhost:3004。")
para(doc, "Chrome 或 Edge 浏览器支持 Web Speech API。若无法使用麦克风，可直接在文本框输入查询语句。")

heading(doc, "9 总结")
para(doc, "本系统实现了通用语音查询的核心流程，能够从语音或自然语言文本中抽取查询条件，并生成 WHERE 子句完成数据检索。系统结构清晰、界面美观、功能完整，满足作业对语音查询系统设计与实现的要求。")

doc.save(OUT)
print(OUT)
