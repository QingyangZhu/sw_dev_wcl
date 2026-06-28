from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "202524131154_朱清杨" / "作业1_软件开发方案" / "2_作业文档说明"
ASSET_DIR = BASE / "图表素材"
OUT = BASE / "作业1_分布式多Agent科研协同平台软件开发方案.docx"


SECTIONS = [
    (
        "摘要",
        [
            "随着科研活动的数据规模、工具链复杂度和跨学科协同需求不断提升，传统单人式、文档式、手工式科研工作流已经难以满足高效率、高质量和可追溯的研究需求。大型语言模型和多Agent协同技术为科研流程自动化提供了新的技术路径。本文提出一个“分布式多Agent科研协同平台”的软件开发方案，面向高校实验室、研究生课题组和企业研发团队，构建由文献检索Agent、实验设计Agent、代码生成Agent、数据分析Agent、论文写作Agent和质量审查Agent组成的智能协同系统。平台采用前后端分离、微服务、消息队列、向量数据库、任务调度与权限治理相结合的技术架构，实现科研任务拆解、多智能体协作、知识库检索、实验过程记录、成果生成和风险审查等功能。",
            "关键词：多Agent；大型语言模型；分布式系统；科研协同；智能软件开发",
        ],
    ),
    (
        "1 开发背景与项目价值",
        [
            "科研工作通常包含选题调研、文献阅读、实验设计、代码实现、数据处理、结果分析、论文撰写和同行反馈等环节。这些环节之间存在强依赖关系，且需要频繁切换工具和资料来源。",
            "研究生在完成课题时常面临文献数量庞大、实验过程难复现、数据分析分散、论文引用整理繁琐、团队协作记录不足等问题。与此同时，直接使用大模型辅助科研又可能带来幻觉、引用不准确、数据泄露和学术诚信风险。",
            "因此，本项目拟设计一个既能利用大模型能力，又能通过分布式任务调度、多Agent协作和过程审计保证可控性的科研协同平台。该平台具有现实应用价值，也具有多Agent科研工作流、大模型质量控制和智能软件工程方法方面的科研探索价值。",
        ],
    ),
    (
        "2 项目建设目标",
        [
            "平台目标是构建一个支持多Agent协作的科研任务系统，支持科研任务拆解、子任务分派、执行状态跟踪和结果汇总。",
            "平台支持文献知识库建设，实现基于向量检索的文献问答和综述生成；支持实验设计、代码生成、数据分析和论文初稿生成；支持导师、学生、审查员等不同角色的权限管理；支持任务日志、提示词、模型输出、人工修改过程的审计记录。",
        ],
    ),
    (
        "3 用户与应用场景",
        [
            "目标用户包括研究生、导师、科研团队负责人、学术审查员和系统管理员。研究生可使用平台进行课题调研、实验实现和论文写作；导师可创建课题方向、审核实验方案并查看学生进度；审查员可检查引用、查重风险和数据合规性。",
            "典型场景包括：用户输入研究目标后，平台自动拆解为文献检索、论文分类、方法归纳、案例设计和报告生成等任务；导师上传核心论文后，系统构建课题知识库并提供带来源的问答；学生提交实验数据后，数据分析Agent生成统计图表，质量审查Agent检查结论是否过度推断。",
        ],
    ),
    (
        "4 技术架构设计",
        [
            "平台采用前后端分离与分布式微服务架构。前端负责用户交互和任务可视化，后端负责业务逻辑、Agent编排、模型调用、知识库检索和数据持久化。Agent服务通过消息队列接收任务，并通过统一任务中心回写执行结果。",
            "系统分为用户交互层、API网关层、业务服务层、Agent协同层、模型与知识层、基础设施层。这样的设计既有利于课程阶段的原型开发，也便于后续扩展为真实科研平台。",
        ],
    ),
    (
        "5 多Agent协同机制",
        [
            "平台中的Agent不是简单聊天机器人，而是具有角色、工具、输入输出规范和质量约束的任务执行单元。主要Agent包括任务规划Agent、文献检索Agent、知识库Agent、实验设计Agent、代码生成Agent、数据分析Agent、论文写作Agent和质量审查Agent。",
            "任务规划Agent负责把用户目标拆分为可执行子任务；文献检索Agent负责查找文献并形成文献卡片；实验设计Agent负责提出实验方案；代码生成Agent负责生成代码和测试脚本；数据分析Agent负责统计分析和图表生成；论文写作Agent负责生成论文草稿；质量审查Agent负责事实、引用、风险和格式审查。",
        ],
    ),
    (
        "6 主要功能设计",
        [
            "用户与权限管理：系统支持管理员、导师、研究生、审查员等角色，不同角色拥有不同菜单和操作权限。",
            "科研项目管理：用户可以创建科研项目，设置研究方向、项目目标、成员、截止日期和阶段性成果。",
            "多Agent任务编排：用户提交研究目标后，任务规划Agent自动拆分任务，并由调度器分派给不同Agent。",
            "文献知识库：平台支持上传PDF、Word、Markdown等文档，自动解析标题、作者、摘要、关键词和正文片段。",
            "实验与代码辅助：实验设计Agent生成实验方案，代码生成Agent生成代码框架、配置文件和测试样例。",
            "论文草稿与质量审查：论文写作Agent生成初稿，质量审查Agent检查事实一致性、引用来源、敏感信息和学术诚信风险。",
        ],
    ),
    (
        "11 风险控制",
        [
            "技术风险方面，多Agent协作链路过长时可能出现任务失败或结果不一致，需设计任务状态机、失败重试机制和人工确认节点。",
            "内容风险方面，大模型生成结果可能存在幻觉，需引入RAG检索、引用溯源、质量审查Agent和人工审核。",
            "数据安全方面，上传论文、实验数据或未公开成果可能泄露，需设置权限控制、敏感数据脱敏、本地模型选项和访问审计。",
            "学术诚信方面，系统生成内容不能直接替代研究者的判断，应保留生成记录和人工修改记录，并要求用户对最终成果负责。",
        ],
    ),
    (
        "12 测试与部署方案",
        [
            "测试内容包括功能测试、接口测试、性能测试、安全测试和可用性测试。重点验证登录、权限、项目、任务、Agent执行、知识库问答、接口返回、越权访问和文件上传限制。",
            "课程原型阶段采用本地部署：前端运行在Node.js开发服务器，后端使用Spring Boot运行，MySQL保存结构化业务数据，MongoDB保存Agent过程记录，本地文件系统保存文献与报告。扩展阶段可采用Docker Compose统一编排部署。",
        ],
    ),
    (
        "13 总结",
        [
            "分布式多Agent科研协同平台面向真实科研场景，具有明确的现实价值和科研探索意义。该项目能够把大模型、多Agent、分布式任务调度、知识库检索和软件工程管理结合起来，既满足课程作业对软件开发方案的要求，也为后续系统实现、数据库应用、语音查询和大模型软件开发研究提供统一案例基础。",
        ],
    ),
]


TECH_ROWS = [
    ("前端", "Vue 3、TypeScript、Element Plus", "构建任务看板和管理界面"),
    ("后端", "Spring Boot、Spring Security", "实现业务服务和权限控制"),
    ("Agent编排", "LangChain4j或自研调度器", "管理多Agent任务流"),
    ("数据库", "MySQL、MongoDB", "分别存储结构化和半结构化数据"),
    ("向量检索", "Milvus、Chroma或pgvector", "支持文献语义检索"),
    ("消息队列", "RabbitMQ或Redis Stream", "实现任务异步调度"),
    ("大模型接口", "OpenAI API、通义千问、智谱等", "支持可替换模型服务"),
    ("部署", "Docker、Nginx", "支持本地和服务器部署"),
]

TEAM_ROWS = [
    ("项目负责人", "1", "需求确认、进度管理、质量把关"),
    ("后端开发", "2", "API、权限、任务调度、数据库设计"),
    ("前端开发", "1", "界面、看板、交互和可视化"),
    ("AI算法与Agent开发", "2", "Agent提示词、RAG流程、模型调用"),
    ("测试与文档", "1", "测试用例、部署说明、用户手册"),
    ("运维部署", "1", "环境配置、日志、服务器部署"),
]

SCHEDULE_ROWS = [
    ("第1阶段", "第1周", "需求分析、竞品调研、方案设计", "软件开发方案"),
    ("第2阶段", "第2周", "数据库设计、权限模型、原型设计", "ER图、原型图"),
    ("第3阶段", "第3-4周", "后端基础服务、用户权限、项目任务模块", "后端接口与数据库"),
    ("第4阶段", "第5周", "多Agent调度、文献知识库、RAG检索", "Agent原型"),
    ("第5阶段", "第6周", "前端页面、任务看板、文档上传", "可演示系统"),
    ("第6阶段", "第7周", "测试、优化、部署、录屏", "测试报告与演示视频"),
    ("第7阶段", "第8周", "文档完善、论文式总结、最终归档", "完整课程提交包"),
]

BUDGET_ROWS = [
    ("云服务器", "800元", "2个月测试服务器"),
    ("对象存储", "100元", "文献、数据集、报告文件"),
    ("大模型API", "1200元", "文献分析、Agent执行、报告生成"),
    ("域名与证书", "100元", "可选，演示部署"),
    ("测试与备用资源", "300元", "数据备份、网络流量"),
    ("合计", "2500元", "课程原型阶段预算"),
]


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


def add_heading(doc, text, level=1):
    p = doc.add_heading(text, level=level)
    for run in p.runs:
        set_font(run, "黑体", 14 if level == 1 else 12, True)
        run.font.color.rgb = RGBColor(0, 0, 0)


def add_para(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.line_spacing = 1.5
    run = p.add_run(text)
    set_font(run, "宋体", 11)


def add_caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_font(run, "宋体", 10, True)


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.style = "Table Grid"
    for i, header in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(header)
        set_font(run, "宋体", 10.5, True)
        shade(cell, "D9EAF7")
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    for row in rows:
        cells = table.add_row().cells
        for i, value in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(value))
            set_font(run, "宋体", 10.5)
            cells[i].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    doc.add_paragraph("")


def add_picture_if_exists(doc, name, width_cm=15):
    img = ASSET_DIR / f"{name}.png"
    if img.exists():
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run()
        run.add_picture(str(img), width=Cm(width_cm))
    else:
        add_para(doc, f"图表文件缺失：{img}")


def build_doc():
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
    run = p.add_run("作业1：软件开发方案")
    set_font(run, "黑体", 20, True)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(20)
    run = p.add_run("分布式多Agent科研协同平台")
    set_font(run, "黑体", 18, True)

    for label in ["学生姓名：朱清杨", "学号：202524131154", "班级：25级软件工程1班", "指导教师：王成良", "完成日期：2026年6月"]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        run = p.add_run(label)
        set_font(run, "宋体", 14)

    doc.add_page_break()

    for title, paras in SECTIONS[:4]:
        add_heading(doc, title)
        for para in paras:
            add_para(doc, para)

    add_heading(doc, "图1 系统总体架构图", 2)
    add_picture_if_exists(doc, "系统总体架构图", 15)
    add_caption(doc, "图1 系统总体架构图")

    for title, paras in SECTIONS[4:6]:
        add_heading(doc, title)
        for para in paras:
            add_para(doc, para)

    add_heading(doc, "图2 多Agent协同流程图", 2)
    add_picture_if_exists(doc, "多Agent协同流程图", 15)
    add_caption(doc, "图2 多Agent协同流程图")

    for title, paras in SECTIONS[6:7]:
        add_heading(doc, title)
        for para in paras:
            add_para(doc, para)

    add_heading(doc, "7 技术选型", 1)
    add_table(doc, ["模块", "技术方案", "说明"], TECH_ROWS)

    add_heading(doc, "8 人员分工", 1)
    add_table(doc, ["角色", "人数", "主要职责"], TEAM_ROWS)
    add_para(doc, "课程作业阶段可由一名学生模拟上述角色，重点完成系统方案、核心模块原型和报告材料。")

    add_heading(doc, "9 进度计划", 1)
    add_table(doc, ["阶段", "时间", "工作内容", "交付物"], SCHEDULE_ROWS)
    add_picture_if_exists(doc, "开发进度甘特图", 15)
    add_caption(doc, "图3 开发进度甘特图")

    add_heading(doc, "10 资金预算", 1)
    add_table(doc, ["费用项", "估算金额", "说明"], BUDGET_ROWS)
    add_para(doc, "如仅完成课程原型，可使用本地环境和少量API额度，实际成本可控制在300元以内。")

    for title, paras in SECTIONS[7:]:
        add_heading(doc, title)
        for para in paras:
            add_para(doc, para)

    add_heading(doc, "附录：图表素材清单", 1)
    for item in ["系统总体架构图.mmd / 系统总体架构图.png / 系统总体架构图.svg", "多Agent协同流程图.mmd / 多Agent协同流程图.png / 多Agent协同流程图.svg", "开发进度甘特图.mmd / 开发进度甘特图.png / 开发进度甘特图.svg"]:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.5)
        run = p.add_run(item)
        set_font(run, "宋体", 11)

    doc.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build_doc()
