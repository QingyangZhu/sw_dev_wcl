const fs = require("fs");
const path = require("path");
const express = require("express");
const session = require("express-session");

const dataDir = path.join(__dirname, "..", "data");
fs.mkdirSync(dataDir, { recursive: true });

const db = require("./db");

const app = express();
const port = Number(process.env.PORT || 3002);

app.use(express.urlencoded({ extended: false }));
app.use(express.json());
app.use(
  session({
    secret: "rbac-research-platform-secret",
    resave: false,
    saveUninitialized: false,
    cookie: { maxAge: 1000 * 60 * 60 * 4 },
  })
);
app.use("/assets", express.static(path.join(__dirname, "..", "public")));

function ensureDatabase() {
  const row = db.prepare("SELECT name FROM sqlite_master WHERE type='table' AND name='users'").get();
  if (!row) {
    require("./init-db");
  }
}

function getUserRoles(userId) {
  return db.prepare(`
    SELECT r.id, r.code, r.name, r.description
    FROM roles r
    JOIN user_role ur ON ur.role_id = r.id
    WHERE ur.user_id = ?
    ORDER BY r.id
  `).all(userId);
}

function getMenu(roleId) {
  return db.prepare(`
    SELECT m.id, m.parent_id, m.code, m.name, m.route, m.icon, m.sort_order, m.description,
           a.can_view, a.can_create, a.can_update, a.can_delete
    FROM modules m
    JOIN role_module_auth a ON a.module_id = m.id
    WHERE a.role_id = ? AND a.can_view = 1
    ORDER BY m.sort_order ASC
  `).all(roleId);
}

function getCurrentContext(req) {
  if (!req.session.user) {
    return null;
  }
  const roleId = req.session.roleId;
  const role = getUserRoles(req.session.user.id).find((item) => item.id === roleId);
  if (!role) {
    return null;
  }
  return {
    user: req.session.user,
    role,
    roles: getUserRoles(req.session.user.id),
    menu: getMenu(roleId),
  };
}

function requireLogin(req, res, next) {
  const context = getCurrentContext(req);
  if (!context) {
    res.redirect("/");
    return;
  }
  req.context = context;
  next();
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function pageShell(title, body, context = null) {
  const menu = context
    ? context.menu.map((item) => `
      <a class="nav-item" href="${item.route}">
        <i data-lucide="${item.icon}"></i>
        <span>${escapeHtml(item.name)}</span>
      </a>`).join("")
    : "";

  const roleSwitcher = context
    ? `<form class="role-switcher" method="post" action="/switch-role">
        <select name="roleId" onchange="this.form.submit()">
          ${context.roles.map((role) => `<option value="${role.id}" ${role.id === context.role.id ? "selected" : ""}>${escapeHtml(role.name)}</option>`).join("")}
        </select>
      </form>`
    : "";

  return `<!doctype html>
  <html lang="zh-CN">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>${escapeHtml(title)}</title>
    <link rel="stylesheet" href="/assets/styles.css" />
    <script src="https://unpkg.com/lucide@latest/dist/umd/lucide.min.js"></script>
  </head>
  <body>
    ${context ? `<aside class="sidebar">
      <div class="brand">
        <div class="brand-mark">A</div>
        <div>
          <strong>Agent Research</strong>
          <span>RBAC权限系统</span>
        </div>
      </div>
      <nav>${menu}</nav>
    </aside>` : ""}
    <main class="${context ? "app-main" : "login-main"}">
      ${context ? `<header class="topbar">
        <div>
          <h1>${escapeHtml(title)}</h1>
          <p>${escapeHtml(context.user.real_name)} · ${escapeHtml(context.role.name)} · ${escapeHtml(context.user.department)}</p>
        </div>
        <div class="topbar-actions">
          ${roleSwitcher}
          <form method="post" action="/logout"><button class="ghost-btn" type="submit">退出</button></form>
        </div>
      </header>` : ""}
      ${body}
    </main>
    <script>lucide.createIcons();</script>
  </body>
  </html>`;
}

function metricCards(items) {
  return `<section class="metric-grid">${items.map((item) => `
    <article class="metric-card">
      <span>${escapeHtml(item.label)}</span>
      <strong>${escapeHtml(item.value)}</strong>
      <p>${escapeHtml(item.note)}</p>
    </article>`).join("")}</section>`;
}

function modulePage(context, moduleCode) {
  const module = context.menu.find((item) => item.code === moduleCode) || context.menu[0];
  const permissions = [
    module.can_view ? "查看" : null,
    module.can_create ? "新增" : null,
    module.can_update ? "修改" : null,
    module.can_delete ? "删除" : null,
  ].filter(Boolean).join(" / ");

  const examples = {
    workspace: [
      ["进行中科研项目", "6", "多Agent软件开发、RAG实验、语音查询等"],
      ["今日Agent任务", "18", "文献检索、代码生成、质量审查并行执行"],
      ["待人工审核", "5", "涉及引用准确性和实验结论确认"],
    ],
    project: [
      ["多Agent科研协同平台", "需求设计", "导师可审核阶段成果"],
      ["通用语音查询系统", "原型开发", "学生可提交模块进展"],
      ["MongoDB学生信息案例", "测试整理", "用于课程数据库作业"],
    ],
    agent: [
      ["文献检索Agent", "运行中", "检索近三年多Agent软件工程论文"],
      ["代码生成Agent", "待确认", "生成RBAC权限管理接口"],
      ["质量审查Agent", "已完成", "输出引用与事实风险报告"],
    ],
    knowledge: [
      ["LLM软件开发论文集", "128篇", "支持语义检索与证据引用"],
      ["课程作业规范", "5份", "用于生成规范化报告"],
      ["实验记录库", "36条", "保存模型输出和人工修改痕迹"],
    ],
    experiment: [
      ["RAG召回率实验", "82.4%", "比较BM25与向量检索组合效果"],
      ["Agent任务耗时分析", "12.8s", "评估并行调度收益"],
      ["权限越权测试", "通过", "验证角色菜单与接口授权一致性"],
    ],
    paper: [
      ["软件开发方案", "已生成", "包含架构、预算、风险控制"],
      ["研究论文草稿", "编写中", "用于作业5研究与实践"],
      ["参考文献清单", "待审查", "由审查Agent核对来源"],
    ],
    review: [
      ["引用真实性检查", "3项风险", "需要补充原始文献来源"],
      ["敏感数据扫描", "通过", "未发现隐私字段外泄"],
      ["AI生成痕迹记录", "完整", "保留提示词、输出和人工修改"],
    ],
    system: [
      ["用户表 users", "4条", "管理员、导师、学生、审查员"],
      ["角色表 roles", "4条", "ADMIN、MENTOR、STUDENT、REVIEWER"],
      ["模块表 modules", "8条", "科研平台业务菜单"],
      ["授权表 role_module_auth", "28条", "角色到菜单模块的CRUD授权"],
    ],
  };

  const rows = examples[module.code] || examples.workspace;
  const table = `<section class="panel">
    <div class="panel-head">
      <div>
        <h2>${escapeHtml(module.name)}</h2>
        <p>${escapeHtml(module.description)}</p>
      </div>
      <span class="permission-chip">当前权限：${escapeHtml(permissions)}</span>
    </div>
    <table>
      <thead><tr><th>对象</th><th>状态/数量</th><th>说明</th></tr></thead>
      <tbody>${rows.map((row) => `<tr><td>${escapeHtml(row[0])}</td><td>${escapeHtml(row[1])}</td><td>${escapeHtml(row[2])}</td></tr>`).join("")}</tbody>
    </table>
  </section>`;

  return pageShell(module.name, `${metricCards([
    { label: "角色", value: context.role.name, note: context.role.description },
    { label: "可访问菜单", value: String(context.menu.length), note: "由RBAC授权表动态生成" },
    { label: "当前模块", value: module.name, note: `模块编码：${module.code}` },
  ])}${table}`, context);
}

ensureDatabase();

app.get("/", (req, res) => {
  if (req.session.user) {
    res.redirect("/dashboard");
    return;
  }
  const error = req.query.error ? `<div class="login-error">用户名、密码或角色不正确</div>` : "";
  const body = `<section class="login-card">
    <div class="login-hero">
      <span>RBAC Demo</span>
      <h1>分布式多Agent科研协同平台</h1>
      <p>选择不同用户角色登录，系统将根据用户角色授权表动态生成业务菜单和功能界面。</p>
    </div>
    <form class="login-form" method="post" action="/login">
      ${error}
      <label>用户名<input name="username" value="admin" autocomplete="username" /></label>
      <label>密码<input name="password" type="password" value="admin123" autocomplete="current-password" /></label>
      <label>登录角色
        <select name="roleCode">
          <option value="ADMIN">系统管理员</option>
          <option value="MENTOR">导师</option>
          <option value="STUDENT">研究生</option>
          <option value="REVIEWER">质量审查员</option>
        </select>
      </label>
      <button type="submit">登录系统</button>
      <div class="account-list">
        <strong>测试账号</strong>
        <span>admin/admin123 管理员</span>
        <span>mentor/mentor123 导师</span>
        <span>student/student123 研究生</span>
        <span>reviewer/review123 审查员</span>
      </div>
    </form>
  </section>`;
  res.send(pageShell("登录", body));
});

app.post("/login", (req, res) => {
  const { username, password, roleCode } = req.body;
  const user = db.prepare("SELECT * FROM users WHERE username = ? AND password = ? AND status = 'enabled'").get(username, password);
  if (!user) {
    res.redirect("/?error=1");
    return;
  }
  const role = db.prepare(`
    SELECT r.*
    FROM roles r
    JOIN user_role ur ON ur.role_id = r.id
    WHERE ur.user_id = ? AND r.code = ?
  `).get(user.id, roleCode);
  if (!role) {
    res.redirect("/?error=1");
    return;
  }
  req.session.user = {
    id: user.id,
    username: user.username,
    real_name: user.real_name,
    department: user.department,
  };
  req.session.roleId = role.id;
  res.redirect("/dashboard");
});

app.post("/switch-role", requireLogin, (req, res) => {
  const roleId = Number(req.body.roleId);
  const allowed = req.context.roles.some((role) => role.id === roleId);
  if (allowed) {
    req.session.roleId = roleId;
  }
  res.redirect("/dashboard");
});

app.post("/logout", (req, res) => {
  req.session.destroy(() => res.redirect("/"));
});

const routeToModule = {
  "/dashboard": "workspace",
  "/projects": "project",
  "/agents": "agent",
  "/knowledge": "knowledge",
  "/experiments": "experiment",
  "/papers": "paper",
  "/reviews": "review",
  "/system": "system",
};

for (const [route, moduleCode] of Object.entries(routeToModule)) {
  app.get(route, requireLogin, (req, res) => {
    const canAccess = req.context.menu.some((item) => item.code === moduleCode);
    if (!canAccess) {
      res.status(403).send(pageShell("无权限访问", `<section class="panel"><h2>无权限访问</h2><p>当前角色没有访问该模块的权限，请切换角色或联系管理员授权。</p></section>`, req.context));
      return;
    }
    res.send(modulePage(req.context, moduleCode));
  });
}

app.get("/api/rbac-tables", requireLogin, (req, res) => {
  res.json({
    users: db.prepare("SELECT id, username, real_name, department, status FROM users").all(),
    roles: db.prepare("SELECT * FROM roles").all(),
    user_role: db.prepare("SELECT * FROM user_role").all(),
    modules: db.prepare("SELECT * FROM modules ORDER BY sort_order").all(),
    role_module_auth: db.prepare("SELECT * FROM role_module_auth").all(),
  });
});

app.listen(port, () => {
  console.log(`RBAC system is running at http://localhost:${port}`);
});
