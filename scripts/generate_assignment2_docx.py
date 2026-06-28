from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "202524131154_朱清杨" / "作业2_RBAC菜单与权限管理系统" / "2_作业文档说明"
OUT = BASE / "作业2_RBAC菜单与权限管理系统报告.docx"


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
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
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
run = p.add_run("作业2：RBAC菜单与用户权限管理系统")
set_font(run, "黑体", 18, True)

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(18)
run = p.add_run("分布式多Agent科研协同平台")
set_font(run, "黑体", 16, True)

for item in ["学生姓名：朱清杨", "学号：202524131154", "班级：25级软件工程1班", "指导教师：王成良", "完成日期：2026年6月"]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    run = p.add_run(item)
    set_font(run, size=14)

doc.add_page_break()

heading(doc, "摘要")
para(doc, "本作业围绕“分布式多Agent科研协同平台”构建一个RBAC菜单与权限管理系统。系统支持用户登录、角色选择、角色授权、菜单动态生成和不同角色进入不同业务界面。系统设计了用户表、角色表、用户角色表、模块表和用户角色授权表，能够根据当前登录用户的角色动态加载科研工作台、科研项目管理、多Agent任务中心、文献知识库、实验与数据分析、论文与报告生成、质量审查中心和系统权限管理等菜单。")
para(doc, "关键词：RBAC；菜单生成；权限管理；多Agent；科研协同平台")

heading(doc, "1 系统背景")
para(doc, "在分布式多Agent科研协同平台中，不同用户承担的职责存在明显差异。导师负责创建课题和审核成果，研究生负责任务执行和成果提交，质量审查员负责检查引用和合规风险，系统管理员负责维护用户、角色、菜单和授权关系。因此，平台需要一套清晰、可扩展的权限管理机制。")

heading(doc, "2 系统功能")
for text in [
    "用户登录：输入用户名、密码并选择角色登录系统。",
    "角色验证：系统校验该用户是否拥有所选角色。",
    "动态菜单：根据用户角色授权表加载可访问菜单。",
    "权限展示：每个模块展示当前角色拥有的查看、新增、修改、删除权限。",
    "多角色界面：管理员、导师、研究生、质量审查员进入系统后看到不同菜单。",
]:
    para(doc, text)

heading(doc, "3 数据库设计")
table(doc, ["表名", "作用"], [
    ("users", "用户表，保存登录账号、姓名、部门和状态"),
    ("roles", "角色表，保存系统管理员、导师、研究生、质量审查员等角色"),
    ("user_role", "用户角色表，维护用户和角色之间的多对多关系"),
    ("modules", "模块表，保存菜单名称、路由、图标、排序和说明"),
    ("role_module_auth", "用户角色授权表，保存角色对模块的查看、新增、修改、删除权限"),
])
table(doc, ["字段", "说明"], [
    ("can_view", "是否允许查看模块，决定菜单是否显示"),
    ("can_create", "是否允许新增数据"),
    ("can_update", "是否允许修改数据"),
    ("can_delete", "是否允许删除数据"),
])

heading(doc, "4 菜单设计")
table(doc, ["菜单", "业务含义"], [
    ("科研工作台", "展示项目统计、待办任务和Agent运行概览"),
    ("科研项目管理", "管理课题、成员、阶段成果和任务进度"),
    ("多Agent任务中心", "创建、调度和监控多Agent科研任务"),
    ("文献知识库", "上传文献、构建知识库并进行证据检索"),
    ("实验与数据分析", "管理实验方案、数据集、分析图表和结论"),
    ("论文与报告生成", "生成论文草稿、课程报告和引用清单"),
    ("质量审查中心", "检查事实、引用、学术诚信和数据合规风险"),
    ("系统权限管理", "维护用户、角色、模块菜单和授权关系"),
])

heading(doc, "5 角色权限设计")
table(doc, ["角色", "可访问模块"], [
    ("系统管理员", "所有模块，包括系统权限管理"),
    ("导师", "工作台、项目管理、Agent任务、知识库、实验分析、论文报告、质量审查"),
    ("研究生", "工作台、项目管理、Agent任务、知识库、实验分析、论文报告"),
    ("质量审查员", "工作台、知识库、论文报告、质量审查"),
])
para(doc, "系统根据用户登录时选择的角色，从授权表中查询 can_view = 1 的模块，并按排序号生成左侧菜单。")

heading(doc, "6 系统实现")
para(doc, "系统使用 Node.js、Express 和 SQLite 实现。Express负责登录、会话和页面路由，SQLite保存RBAC数据。系统启动时可通过初始化脚本创建数据库表并写入测试数据。")
para(doc, "核心流程为：用户访问登录页，输入用户名、密码并选择角色；后端验证用户密码和用户角色关系；登录成功后将用户信息和当前角色写入Session；页面请求时根据当前角色查询授权模块；后端生成菜单并渲染不同业务界面。")

heading(doc, "7 测试账号")
table(doc, ["用户名", "密码", "角色", "说明"], [
    ("admin", "admin123", "系统管理员", "可访问全部菜单"),
    ("mentor", "mentor123", "导师", "可管理课题并审核成果"),
    ("student", "student123", "研究生", "可执行任务并提交成果"),
    ("reviewer", "review123", "质量审查员", "可访问质量审查相关模块"),
])

heading(doc, "8 测试结果")
para(doc, "经测试，管理员登录后可以看到“系统权限管理”菜单；研究生登录后可以看到“论文与报告生成”，但不能看到“系统权限管理”；质量审查员可以看到“质量审查中心”，但不能看到“多Agent任务中心”。测试结果说明系统能够根据角色正确生成菜单并限制访问范围。")

heading(doc, "9 安装运行")
para(doc, "进入源代码目录后执行 npm install 安装依赖，执行 npm run init-db 初始化数据库，执行 npm start 启动系统。系统访问地址为 http://localhost:3002。")

heading(doc, "10 总结")
para(doc, "本系统完成了RBAC权限管理的核心要求，包括用户表、角色表、用户角色表、模块表和用户角色授权表设计，实现了完整登录界面和按角色动态生成菜单功能。系统业务背景采用分布式多Agent科研协同平台，菜单结构具有实际应用逻辑，能够作为后续课程作业系统开发的权限基础。")

doc.save(OUT)
print(OUT)
