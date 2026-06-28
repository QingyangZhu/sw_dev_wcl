# MongoDB学生信息管理系统报告

课程名称：软件开发案例

作业题目：作业3 MongoDB数据库编程应用案例

系统名称：科研团队学生信息管理系统

学生姓名：朱清杨

学号：202524131154

班级：25级软件工程1班

指导教师：王成良

完成日期：2026年6月

---

## 摘要

本作业基于 Java Spring Boot 和 MongoDB 设计并实现了一个科研团队学生信息管理系统。系统以研究生科研团队为业务场景，围绕学生基本信息、研究方向、导师、课题项目和学分状态等数据，实现学生信息的新增、查询、修改和删除功能。系统采用 Spring Data MongoDB 访问 MongoDB 数据库，前端页面使用 Thymeleaf 和 CSS 实现，界面简洁美观，功能完整，能够作为 NoSQL 数据库编程技术的课程案例。

关键词：MongoDB；Spring Boot；NoSQL；学生信息管理；CRUD

## 1 开发背景

MongoDB 是典型的文档型 NoSQL 数据库，适合保存结构灵活、字段可能持续扩展的数据。对于科研团队学生档案而言，除基础的学号、姓名、班级外，还可能包含研究方向、课题项目、导师、科研状态等信息，数据结构比传统固定表格更灵活。因此，本作业选择 MongoDB 作为数据存储，并通过 Java Web 系统完成数据库编程应用。

## 2 系统目标

系统目标如下：

1. 掌握 MongoDB 的安装、启动和基本使用方式。
2. 使用 Java 语言开发基于 MongoDB 的 Web 应用系统。
3. 实现学生信息的增删改查。
4. 提供美观、可操作的用户界面。
5. 提供必要的作业报告和安装部署说明。

## 3 技术架构

系统采用 Spring Boot 单体 Web 架构：

- 表现层：Thymeleaf 模板页面和 CSS 样式。
- 控制层：Spring MVC Controller 处理页面请求。
- 业务层：StudentService 封装查询、新增、修改、删除逻辑。
- 数据访问层：Spring Data MongoDB Repository。
- 数据库：MongoDB，数据库名为 `research_student_db`，集合名为 `students`。

## 4 MongoDB集合设计

集合名称：`students`

| 字段 | 类型 | 说明 |
|---|---|---|
| _id | ObjectId | MongoDB文档主键 |
| studentNo | String | 学号，唯一索引 |
| name | String | 姓名 |
| className | String | 班级 |
| researchDirection | String | 研究方向 |
| credits | Integer | 已修学分 |
| email | String | 邮箱 |
| phone | String | 手机号 |
| advisor | String | 导师 |
| project | String | 课题项目 |
| joinedAt | Date | 入学日期 |
| status | String | 学籍或科研状态 |

## 5 功能实现

### 5.1 学生列表与查询

系统首页展示学生信息列表，并提供关键词查询功能。用户可以按姓名、学号或研究方向搜索学生。

### 5.2 新增学生

用户点击“新增学生”按钮进入表单页面，填写学生信息后提交。系统将数据保存到 MongoDB 的 `students` 集合。

### 5.3 修改学生

用户在列表中点击“编辑”按钮进入编辑页面。系统读取原有 MongoDB 文档并回显，修改后保存。

### 5.4 删除学生

用户在列表中点击“删除”按钮，确认后系统根据 MongoDB 文档ID删除学生记录。

### 5.5 示例数据初始化

系统首次启动时，如果 `students` 集合为空，会自动插入4条科研团队学生样例数据，便于演示。

## 6 运行测试

测试环境如下：

| 项目 | 版本 |
|---|---|
| JDK | 17 |
| Maven | 3.9.2 |
| MongoDB | 4.4.29 |
| Spring Boot | 3.3.7 |

测试结果：

| 测试项 | 测试结果 |
|---|---|
| 首页访问 | 通过 |
| 学生列表展示 | 通过 |
| 关键词查询 | 通过 |
| 新增学生 | 通过 |
| 修改学生 | 通过 |
| 删除学生 | 通过 |
| MongoDB数据持久化 | 通过 |

## 7 安装运行

启动 MongoDB：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\start-mongodb-local.ps1
```

进入系统源码目录：

```powershell
cd 202524131154_朱清杨/作业3_MongoDB学生信息管理系统/1_源代码/mongodb-student-system
```

启动系统：

```powershell
mvn spring-boot:run
```

访问地址：

```text
http://localhost:8083
```

## 8 总结

本系统完成了基于 MongoDB 的数据库编程应用案例，使用 Java Spring Boot 实现了学生信息的增删改查，并提供了可视化 Web 界面。通过本作业，可以掌握 MongoDB 文档数据库的基本使用方式、Spring Data MongoDB 的开发模式，以及 NoSQL 数据库在实际业务系统中的应用方法。
