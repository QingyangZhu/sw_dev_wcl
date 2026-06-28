# 通用语音查询系统

本系统使用浏览器 Web Speech API 完成语音转文本，后端使用 Node.js + Express 对文本进行关键词抽取，并生成 SQL 风格 WHERE 子句，最后查询学生科研数据。

## 启动

```powershell
npm install
npm start
```

访问地址：

```text
http://localhost:3004
```

## 示例查询

- 查询导师王成良的多Agent方向在读学生
- 查询25级软件工程1班研究方向是MongoDB的学生
- 查询学分大于30的在读学生

## 说明

Chrome 或 Edge 浏览器支持 Web Speech API。若无法使用麦克风，可直接输入文本执行查询。
