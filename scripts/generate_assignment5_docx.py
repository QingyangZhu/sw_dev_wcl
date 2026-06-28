from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "202524131154_朱清杨" / "作业5_大模型软件开发方法研究" / "2_作业文档说明"
ASSET = BASE / "图表素材"
OUT = BASE / "作业5_大模型软件开发方法研究论文.docx"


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


def picture(doc, file_name, caption):
    img = ASSET / file_name
    if img.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(img), width=Cm(15))
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = cap.add_run(caption)
        set_font(run, size=10, bold=True)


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
p.paragraph_format.space_before = Pt(76)
run = p.add_run("软件开发案例课程作业")
set_font(run, "黑体", 24, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(42)
run = p.add_run("作业5：研究与实践")
set_font(run, "黑体", 20, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
run = p.add_run("基于多Agent编排的大模型软件开发流水线方法研究")
set_font(run, "黑体", 16, True)

for item in ["学生姓名：朱清杨", "学号：202524131154", "班级：25级软件工程1班", "指导教师：王成良", "完成日期：2026年6月"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(item)
    set_font(run, size=14)

doc.add_page_break()

heading(doc, "摘要")
para(doc, "生成式大模型正在改变软件开发方式，但单一对话式使用大模型往往存在任务边界不清、上下文遗忘、代码质量不稳定、测试不足和过程不可追溯等问题。为提升大模型辅助大型软件开发的工程可控性，本文提出一种基于多Agent编排的大模型软件开发流水线方法。该方法将软件开发过程拆分为需求分析Agent、架构设计Agent、代码实现Agent、测试验证Agent、文档生成Agent和质量审查Agent等协作角色，并通过任务规划、上下文沉淀、工具调用、自动验证和人工审核形成闭环。")
para(doc, "关键词：大模型；多Agent；软件开发流水线；智能软件工程；代码生成")

heading(doc, "1 引言")
para(doc, "随着大型语言模型在代码生成、自然语言理解和文档生成方面能力不断提升，软件开发正在从人工主导、工具辅助逐渐走向人机协同、Agent协作的新阶段。开发者可以使用大模型完成需求分析、架构设计、代码实现、测试用例生成、缺陷定位和文档编写等任务。")
para(doc, "然而，直接使用单个聊天窗口完成大型软件开发仍存在局限。大型项目通常包含多个模块，单轮对话难以长期保持清晰上下文；模型生成代码可能存在语法错误、依赖冲突或业务理解偏差；开发过程中的设计决策、测试证据和文档说明如果没有系统记录，最终交付质量难以保证。")

heading(doc, "2 研究背景")
para(doc, "大模型可以理解自然语言需求，并生成代码、脚本、配置文件和说明文档。在课程项目中，大模型可用于快速生成 Spring Boot、Node.js、MongoDB、RBAC 等系统原型，大幅降低初始开发成本。")
para(doc, "多Agent方法强调不同智能体承担不同职责。例如需求Agent负责澄清目标，架构Agent负责模块划分，开发Agent负责编码，测试Agent负责验证，文档Agent负责报告生成，审查Agent负责风险检查。相比单一模型对话，多Agent结构更接近真实软件团队分工。")

heading(doc, "3 方法描述")
para(doc, "本文提出的多Agent软件开发流水线包括需求分析Agent、架构设计Agent、代码实现Agent、测试验证Agent、文档生成Agent和质量审查Agent。需求分析Agent识别目标与约束，架构设计Agent负责技术选型和模块划分，代码实现Agent生成源码与配置，测试验证Agent运行编译、接口、页面和数据库验证，文档生成Agent生成报告与说明，质量审查Agent检查完整性、风险和格式。")
picture(doc, "多Agent软件开发流水线.png", "图1 多Agent软件开发流水线")

heading(doc, "4 过程描述")
para(doc, "本研究采用规划、实现、验证、文档、审查的循环过程。首先根据课程要求建立统一提交目录，将五个作业分别划分为源代码、作业文档说明、运行演示视频和安装部署说明四类材料。然后选择分布式多Agent科研协同平台作为统一主线，使各作业之间具有业务关联。")
para(doc, "在实现阶段，大模型协助完成软件开发方案、RBAC权限系统、MongoDB学生信息管理系统和通用语音查询系统。每个系统完成后执行运行验证，并生成作业报告和安装说明。")

heading(doc, "5 案例实现")
para(doc, "案例以分布式多Agent科研协同平台为主题。该平台面向研究生科研团队，支持科研项目管理、Agent任务调度、文献知识库、实验数据分析、论文报告生成和质量审查。")
picture(doc, "课程案例映射图.png", "图2 课程案例映射图")
table(doc, ["案例", "实现内容", "验证方式"], [
    ("作业1 软件开发方案", "平台背景、架构、功能、预算、风险控制", "检查文档结构和图表"),
    ("作业2 RBAC权限系统", "登录、角色选择、动态菜单、授权表", "验证不同角色菜单差异"),
    ("作业3 MongoDB系统", "学生信息增删改查", "验证编译、页面、MongoDB CRUD"),
    ("作业4 语音查询系统", "语音转文本、关键词抽取、WHERE子句生成", "验证查询API和页面展示"),
])

heading(doc, "6 方法效果分析")
para(doc, "多Agent流水线能够将复杂任务拆解为多个阶段，减少从零开始搭建项目的时间。通过模板化目录、自动生成代码和自动生成文档，可以较快形成可运行系统。")
para(doc, "通过测试验证Agent和质量审查Agent，可以及时发现问题。例如在作业四中，查询解析曾将“王成良的”错误识别为导师姓名，经过测试后修正了关键词抽取规则。")
para(doc, "每个作业均保留源码、报告、安装说明和测试结果，开发过程更容易复盘，也便于教师验收。")

heading(doc, "7 风险与控制")
table(doc, ["风险", "表现", "控制措施"], [
    ("模型幻觉", "生成不存在的接口或错误结论", "通过运行验证和人工审查确认"),
    ("依赖冲突", "包版本不兼容或安装失败", "锁定版本并提供安装说明"),
    ("测试不足", "功能看似完成但实际不可用", "执行编译、接口、页面和数据库验证"),
    ("数据安全", "上传隐私数据到外部模型", "使用脱敏数据和本地示例数据"),
    ("文档不规范", "缺少封面、摘要或参考文献", "使用统一文档模板生成"),
])

heading(doc, "8 结论")
para(doc, "本文提出并实践了一种基于多Agent编排的大模型软件开发流水线方法。该方法将大模型能力嵌入需求分析、架构设计、代码实现、测试验证、文档生成和质量审查等环节，使大模型辅助开发从单点工具使用转向过程化、工程化的软件生产方式。通过课程案例实践可以看出，多Agent流水线能够提升开发效率、交付完整性和过程可追溯性，但仍需结合自动化测试和人工审查控制风险。")

heading(doc, "参考文献")
refs = [
    "[1] Lewis P, Perez E, Piktus A, et al. Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks. NeurIPS, 2020.",
    "[2] Yao S, Zhao J, Yu D, et al. ReAct: Synergizing Reasoning and Acting in Language Models. ICLR, 2023.",
    "[3] Hong S, Zheng X, Chen J, et al. MetaGPT: Meta Programming for A Multi-Agent Collaborative Framework. ICLR, 2024.",
    "[4] Qian C, Cong X, Yang C, et al. Communicative Agents for Software Development. arXiv preprint arXiv:2307.07924, 2023.",
    "[5] Microsoft. AI-assisted software development and GitHub Copilot documentation. 2024.",
    "[6] OpenAI. GPT models and software engineering assistance documentation. 2024.",
]
for ref in refs:
    p = doc.add_paragraph()
    run = p.add_run(ref)
    set_font(run, size=10.5)

doc.save(OUT)
print(OUT)
