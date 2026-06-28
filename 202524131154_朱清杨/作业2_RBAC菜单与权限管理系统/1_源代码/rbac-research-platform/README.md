# RBAC菜单与权限管理系统

本系统以“分布式多Agent科研协同平台”为业务背景，实现用户登录、角色选择、菜单动态生成和角色授权展示。

## 启动

```powershell
npm install
npm run init-db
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

## 数据表

- `users`：用户表
- `roles`：角色表
- `user_role`：用户角色表
- `modules`：模块表
- `role_module_auth`：用户角色授权表
