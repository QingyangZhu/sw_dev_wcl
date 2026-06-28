# 课程作业开发环境说明

## 已确认可用

- JDK 17
- Maven 3.9.2
- Node.js 22
- npm 11
- Python 3.13
- Git
- IntelliJ IDEA
- WPS Office
- MongoDB Server 4.4.29 便携版
- MongoDB Shell 2.8.3 便携版
- MongoDB Compass 1.49.9
- Mermaid CLI 11.15.0

## MongoDB 使用方式

本机曾通过 winget 安装 MongoDB Server 8.3.4，但该版本在当前 Windows 环境中启动失败。因此本项目使用工作区内解压的 MongoDB 4.4.29 便携版作为课程开发数据库。

启动 MongoDB：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\start-mongodb-local.ps1
```

打开 MongoDB Shell：

```powershell
powershell -ExecutionPolicy Bypass -File scripts\open-mongosh.ps1
```

默认连接地址：

```text
mongodb://127.0.0.1:27017
```

MongoDB Compass 路径：

```text
C:\Users\qingyang\AppData\Local\MongoDBCompass\MongoDBCompass.exe
```

## 环境检查

```powershell
powershell -ExecutionPolicy Bypass -File scripts\check-env.ps1
```

## 图表与文档

项目已安装 Mermaid CLI，可用于生成架构图、流程图和 ER 图。

```powershell
npx mmdc --version
```

Graphviz、Pandoc、OBS 未能在当前非管理员终端中完成系统级安装。后续可采用以下替代方案：

- 图表：优先使用 Mermaid CLI，必要时用 draw.io 或 WPS 手工润色。
- 文档：使用 WPS Office 编写并导出 PDF。
- 录屏：使用 Windows 自带录屏、WPS 录屏或后续手动安装 OBS。
