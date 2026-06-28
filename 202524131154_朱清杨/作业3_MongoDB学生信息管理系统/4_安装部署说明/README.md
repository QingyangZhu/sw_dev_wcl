# 作业3 安装部署说明

## 环境要求

- JDK 17
- Maven 3.9+
- MongoDB 4.4+

## 启动 MongoDB

在项目根目录 `D:\textmm\sw_dev` 执行：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\start-mongodb-local.ps1
```

MongoDB 默认连接地址：

```text
mongodb://127.0.0.1:27017
```

## 启动学生信息管理系统

进入源码目录：

```powershell
cd 202524131154_朱清杨/作业3_MongoDB学生信息管理系统/1_源代码/mongodb-student-system
```

编译并启动：

```powershell
mvn spring-boot:run
```

或直接运行已打包 jar：

```powershell
mvn -DskipTests package
java -jar target/mongodb-student-system-1.0.0.jar
```

访问地址：

```text
http://localhost:8083
```

## 数据库信息

- 数据库：`research_student_db`
- 集合：`students`
- 说明：系统首次启动时会自动插入4条学生示例数据。

## 功能说明

系统支持：

- 学生信息列表展示
- 按姓名、学号、研究方向搜索
- 新增学生
- 修改学生
- 删除学生
- MongoDB 数据持久化
