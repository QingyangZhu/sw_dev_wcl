const fs = require("fs");
const path = require("path");
const db = require("./db");

const dataDir = path.join(__dirname, "..", "data");
fs.mkdirSync(dataDir, { recursive: true });

db.exec(`
DROP TABLE IF EXISTS role_module_auth;
DROP TABLE IF EXISTS user_role;
DROP TABLE IF EXISTS modules;
DROP TABLE IF EXISTS roles;
DROP TABLE IF EXISTS users;

CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  password TEXT NOT NULL,
  real_name TEXT NOT NULL,
  department TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'enabled',
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE roles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  description TEXT NOT NULL
);

CREATE TABLE user_role (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  role_id INTEGER NOT NULL,
  UNIQUE(user_id, role_id),
  FOREIGN KEY(user_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY(role_id) REFERENCES roles(id) ON DELETE CASCADE
);

CREATE TABLE modules (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  parent_id INTEGER,
  code TEXT NOT NULL UNIQUE,
  name TEXT NOT NULL,
  route TEXT NOT NULL,
  icon TEXT NOT NULL,
  sort_order INTEGER NOT NULL DEFAULT 0,
  description TEXT NOT NULL,
  FOREIGN KEY(parent_id) REFERENCES modules(id) ON DELETE CASCADE
);

CREATE TABLE role_module_auth (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  role_id INTEGER NOT NULL,
  module_id INTEGER NOT NULL,
  can_view INTEGER NOT NULL DEFAULT 1,
  can_create INTEGER NOT NULL DEFAULT 0,
  can_update INTEGER NOT NULL DEFAULT 0,
  can_delete INTEGER NOT NULL DEFAULT 0,
  UNIQUE(role_id, module_id),
  FOREIGN KEY(role_id) REFERENCES roles(id) ON DELETE CASCADE,
  FOREIGN KEY(module_id) REFERENCES modules(id) ON DELETE CASCADE
);
`);

const insertUser = db.prepare("INSERT INTO users (username, password, real_name, department) VALUES (?, ?, ?, ?)");
const insertRole = db.prepare("INSERT INTO roles (code, name, description) VALUES (?, ?, ?)");
const insertUserRole = db.prepare("INSERT INTO user_role (user_id, role_id) VALUES (?, ?)");
const insertModule = db.prepare("INSERT INTO modules (parent_id, code, name, route, icon, sort_order, description) VALUES (?, ?, ?, ?, ?, ?, ?)");
const insertAuth = db.prepare(`
  INSERT INTO role_module_auth (role_id, module_id, can_view, can_create, can_update, can_delete)
  VALUES (?, ?, ?, ?, ?, ?)
`);

const users = [
  ["admin", "admin123", "平台管理员", "智能科研平台运维组"],
  ["mentor", "mentor123", "王成良", "软件工程研究中心"],
  ["student", "student123", "朱清杨", "25级软件工程1班"],
  ["reviewer", "review123", "学术审查员", "科研质量办公室"]
];

const roles = [
  ["ADMIN", "系统管理员", "维护用户、角色、菜单、授权和系统参数"],
  ["MENTOR", "导师", "创建课题、审核任务、查看团队科研进展"],
  ["STUDENT", "研究生", "参与科研项目、执行Agent任务、提交成果"],
  ["REVIEWER", "质量审查员", "审查生成内容、引用证据和合规风险"]
];

const moduleRows = [
  [null, "workspace", "科研工作台", "/dashboard", "layout-dashboard", 10, "查看项目统计、待办任务和Agent运行概览"],
  [null, "project", "科研项目管理", "/projects", "folder-kanban", 20, "管理课题、成员、阶段成果和任务进度"],
  [null, "agent", "多Agent任务中心", "/agents", "bot", 30, "创建、调度和监控多Agent科研任务"],
  [null, "knowledge", "文献知识库", "/knowledge", "book-open-text", 40, "上传文献、构建知识库并进行证据检索"],
  [null, "experiment", "实验与数据分析", "/experiments", "chart-no-axes-combined", 50, "管理实验方案、数据集、分析图表和结论"],
  [null, "paper", "论文与报告生成", "/papers", "file-pen-line", 60, "生成论文草稿、课程报告和引用清单"],
  [null, "review", "质量审查中心", "/reviews", "shield-check", 70, "检查事实、引用、学术诚信和数据合规风险"],
  [null, "system", "系统权限管理", "/system", "settings", 80, "维护用户、角色、模块菜单和授权关系"],
];

const userIds = new Map();
for (const user of users) {
  const info = insertUser.run(...user);
  userIds.set(user[0], info.lastInsertRowid);
}

const roleIds = new Map();
for (const role of roles) {
  const info = insertRole.run(...role);
  roleIds.set(role[0], info.lastInsertRowid);
}

insertUserRole.run(userIds.get("admin"), roleIds.get("ADMIN"));
insertUserRole.run(userIds.get("mentor"), roleIds.get("MENTOR"));
insertUserRole.run(userIds.get("student"), roleIds.get("STUDENT"));
insertUserRole.run(userIds.get("reviewer"), roleIds.get("REVIEWER"));

const moduleIds = new Map();
for (const row of moduleRows) {
  const info = insertModule.run(...row);
  moduleIds.set(row[1], info.lastInsertRowid);
}

const authMatrix = {
  ADMIN: {
    workspace: [1, 1, 1, 1],
    project: [1, 1, 1, 1],
    agent: [1, 1, 1, 1],
    knowledge: [1, 1, 1, 1],
    experiment: [1, 1, 1, 1],
    paper: [1, 1, 1, 1],
    review: [1, 1, 1, 1],
    system: [1, 1, 1, 1],
  },
  MENTOR: {
    workspace: [1, 0, 0, 0],
    project: [1, 1, 1, 0],
    agent: [1, 1, 1, 0],
    knowledge: [1, 1, 1, 0],
    experiment: [1, 1, 1, 0],
    paper: [1, 1, 1, 0],
    review: [1, 0, 1, 0],
  },
  STUDENT: {
    workspace: [1, 0, 0, 0],
    project: [1, 0, 1, 0],
    agent: [1, 1, 0, 0],
    knowledge: [1, 1, 0, 0],
    experiment: [1, 1, 1, 0],
    paper: [1, 1, 1, 0],
  },
  REVIEWER: {
    workspace: [1, 0, 0, 0],
    knowledge: [1, 0, 0, 0],
    paper: [1, 0, 1, 0],
    review: [1, 1, 1, 0],
  },
};

for (const [roleCode, modules] of Object.entries(authMatrix)) {
  for (const [moduleCode, perms] of Object.entries(modules)) {
    insertAuth.run(roleIds.get(roleCode), moduleIds.get(moduleCode), ...perms);
  }
}

console.log(`RBAC database initialized: ${path.join(dataDir, "rbac.sqlite")}`);
