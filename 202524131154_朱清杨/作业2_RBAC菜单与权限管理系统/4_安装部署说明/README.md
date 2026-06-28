# 作业2 安装部署说明

## 环境要求

- Node.js 18或以上版本
- npm
- Windows、macOS 或 Linux 均可运行

## 源码目录

```text
作业2_RBAC菜单与权限管理系统/1_源代码/rbac-research-platform
```

## 安装依赖

```powershell
cd 202524131154_朱清杨/作业2_RBAC菜单与权限管理系统/1_源代码/rbac-research-platform
npm install
```

## 初始化数据库

```powershell
npm run init-db
```

数据库文件生成位置：

```text
data/rbac.sqlite
```

## 启动系统

```powershell
npm start
```

访问地址：

```text
http://localhost:3002
```

## 测试账号

| 用户名 | 密码 | 角色 |
|---|---|---|
| admin | admin123 | 系统管理员 |
| mentor | mentor123 | 导师 |
| student | student123 | 研究生 |
| reviewer | review123 | 质量审查员 |

登录时需要选择与账号匹配的角色。不同角色登录后会看到不同的菜单内容。
