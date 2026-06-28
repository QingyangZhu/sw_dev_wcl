# MongoDB学生信息管理系统

本系统使用 Java Spring Boot + MongoDB 开发，实现学生信息的增删改查和关键词搜索。

## 环境要求

- JDK 17
- Maven 3.9+
- MongoDB 4.4+

## 启动MongoDB

在项目根目录 `D:\textmm\sw_dev` 执行：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\start-mongodb-local.ps1
```

## 启动系统

进入本目录：

```powershell
cd 202524131154_朱清杨/作业3_MongoDB学生信息管理系统/1_源代码/mongodb-student-system
mvn spring-boot:run
```

访问地址：

```text
http://localhost:8083
```

## MongoDB信息

- 数据库：`research_student_db`
- 集合：`students`
- 连接地址：`mongodb://127.0.0.1:27017/research_student_db`
