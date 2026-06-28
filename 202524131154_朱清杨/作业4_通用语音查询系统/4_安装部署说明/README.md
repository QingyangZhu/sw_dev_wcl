# 作业4 安装部署说明

## 环境要求

- Node.js 18 或以上版本
- npm
- Chrome 或 Edge 浏览器

## 源码目录

```text
作业4_通用语音查询系统/1_源代码/voice-query-system
```

## 安装依赖

```powershell
cd 202524131154_朱清杨/作业4_通用语音查询系统/1_源代码/voice-query-system
npm install
```

## 启动系统

```powershell
npm start
```

访问地址：

```text
http://localhost:3004
```

## 语音识别说明

系统使用浏览器 Web Speech API 完成语音转文本。Chrome 或 Edge 浏览器支持较好。首次使用麦克风时，浏览器可能会询问麦克风权限，需要允许后才能进行语音识别。

如果浏览器或环境不支持语音识别，也可以直接在文本框输入查询语句，系统仍会完成关键词抽取、WHERE 子句生成和数据查询。

## 示例查询

- 查询导师王成良的多Agent方向在读学生
- 查询25级软件工程1班研究方向是MongoDB的学生
- 查询学分大于30的在读学生
