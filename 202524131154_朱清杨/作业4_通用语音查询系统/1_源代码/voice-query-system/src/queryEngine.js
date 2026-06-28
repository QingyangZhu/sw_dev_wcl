const students = [
  {
    studentNo: "202524131154",
    name: "朱清杨",
    className: "25级软件工程1班",
    researchDirection: "多Agent软件开发",
    advisor: "王成良",
    project: "分布式多Agent科研协同平台",
    credits: 36,
    status: "在读",
  },
  {
    studentNo: "202524131155",
    name: "李文博",
    className: "25级软件工程1班",
    researchDirection: "RAG知识库系统",
    advisor: "王成良",
    project: "科研文献知识库构建",
    credits: 32,
    status: "在读",
  },
  {
    studentNo: "202524131156",
    name: "陈思雨",
    className: "25级软件工程1班",
    researchDirection: "语音查询与NLP",
    advisor: "王成良",
    project: "通用语音查询系统",
    credits: 28,
    status: "在读",
  },
  {
    studentNo: "202524131157",
    name: "周航",
    className: "25级软件工程1班",
    researchDirection: "MongoDB数据应用",
    advisor: "王成良",
    project: "学生科研档案管理",
    credits: 30,
    status: "在读",
  },
  {
    studentNo: "202424131201",
    name: "赵明",
    className: "24级软件工程2班",
    researchDirection: "分布式系统",
    advisor: "刘海",
    project: "微服务调度平台",
    credits: 48,
    status: "在读",
  },
  {
    studentNo: "202324131088",
    name: "孙雅",
    className: "23级软件工程1班",
    researchDirection: "智能测试",
    advisor: "王成良",
    project: "AI辅助测试用例生成",
    credits: 62,
    status: "毕业",
  },
];

const fieldLabels = {
  studentNo: "学号",
  name: "姓名",
  className: "班级",
  researchDirection: "研究方向",
  advisor: "导师",
  project: "课题项目",
  credits: "学分",
  status: "状态",
};

function normalize(text) {
  return String(text || "")
    .trim()
    .replace(/\s+/g, "")
    .replace(/[，。！？；：,.!?;:]/g, " ");
}

function findFirst(text, patterns) {
  for (const pattern of patterns) {
    const match = text.match(pattern);
    if (match && match[1]) {
      return match[1].trim();
    }
  }
  return "";
}

function includesAny(text, words) {
  return words.find((word) => text.includes(word));
}

function parseQuery(input) {
  const rawText = String(input || "").trim();
  const text = normalize(rawText);
  const conditions = [];
  const keywords = [];

  const knownNames = students.map((item) => item.name);
  const knownAdvisors = [...new Set(students.map((item) => item.advisor))];
  const knownStatuses = ["在读", "毕业", "休学"];
  const knownDirections = ["多Agent", "RAG", "知识库", "语音", "NLP", "MongoDB", "分布式", "智能测试", "软件开发"];

  const studentNo = findFirst(text, [/学号(?:是|为|等于)?([0-9]{6,})/, /([0-9]{12})/]);
  if (studentNo) {
    conditions.push({ field: "studentNo", op: "=", value: studentNo });
    keywords.push(studentNo);
  }

  const className = findFirst(text, [/([0-9]{2}级[^ ]{0,8}班)/, /(软件工程[一二三四五六七八九十0-9]+班)/]);
  if (className) {
    const normalizedClass = className
      .replace("一班", "1班")
      .replace("二班", "2班")
      .replace("三班", "3班")
      .replace("四班", "4班");
    conditions.push({ field: "className", op: "LIKE", value: normalizedClass });
    keywords.push(normalizedClass);
  }

  const explicitAdvisor = findFirst(text, [/导师(?:是|为|叫)?([^ 的,，。]{2,4})/, /([^ 的,，。]{2,4})导师/]);
  const advisor = cleanupValue(explicitAdvisor) || knownAdvisors.find((item) => text.includes(item));
  if (advisor) {
    conditions.push({ field: "advisor", op: "=", value: advisor });
    keywords.push(advisor);
  }

  const name = knownNames.find((item) => text.includes(item));
  if (name) {
    conditions.push({ field: "name", op: "=", value: name });
    keywords.push(name);
  }

  const status = knownStatuses.find((item) => text.includes(item));
  if (status) {
    conditions.push({ field: "status", op: "=", value: status });
    keywords.push(status);
  }

  const direction = includesAny(text, knownDirections);
  if (direction) {
    conditions.push({ field: "researchDirection", op: "LIKE", value: direction });
    keywords.push(direction);
  }

  const project = findFirst(text, [/项目(?:是|为|包含)?([^ ]{2,20})/, /课题(?:是|为|包含)?([^ ]{2,20})/]);
  if (project) {
    conditions.push({ field: "project", op: "LIKE", value: project });
    keywords.push(project);
  }

  const creditGt = findFirst(text, [/学分(?:超过|大于)([0-9]+)/]);
  if (creditGt) {
    conditions.push({ field: "credits", op: ">", value: Number(creditGt) });
    keywords.push(`学分>${creditGt}`);
  }

  const creditGte = findFirst(text, [/学分(?:大于等于|不少于|至少)([0-9]+)/]);
  if (creditGte) {
    conditions.push({ field: "credits", op: ">=", value: Number(creditGte) });
    keywords.push(`学分>=${creditGte}`);
  }

  const creditLt = findFirst(text, [/学分(?:低于|小于)([0-9]+)/]);
  if (creditLt) {
    conditions.push({ field: "credits", op: "<", value: Number(creditLt) });
    keywords.push(`学分<${creditLt}`);
  }

  const creditLte = findFirst(text, [/学分(?:小于等于|不超过|至多)([0-9]+)/]);
  if (creditLte) {
    conditions.push({ field: "credits", op: "<=", value: Number(creditLte) });
    keywords.push(`学分<=${creditLte}`);
  }

  return {
    rawText,
    normalizedText: text,
    keywords: [...new Set(keywords)],
    conditions: dedupeConditions(conditions),
  };
}

function cleanupValue(value) {
  return String(value || "")
    .replace(/[的地得]$/g, "")
    .trim();
}

function dedupeConditions(conditions) {
  const seen = new Set();
  return conditions.filter((condition) => {
    const key = `${condition.field}:${condition.op}:${condition.value}`;
    if (seen.has(key)) {
      return false;
    }
    seen.add(key);
    return true;
  });
}

function toWhereClause(conditions) {
  if (!conditions.length) {
    return "1 = 1";
  }
  return conditions
    .map((condition) => {
      const label = fieldLabels[condition.field] || condition.field;
      if (condition.op === "LIKE") {
        return `${label} LIKE '%${condition.value}%'`;
      }
      if (typeof condition.value === "number") {
        return `${label} ${condition.op} ${condition.value}`;
      }
      return `${label} ${condition.op} '${condition.value}'`;
    })
    .join(" AND ");
}

function matchesCondition(row, condition) {
  const value = row[condition.field];
  if (condition.op === "LIKE") {
    return String(value || "").toLowerCase().includes(String(condition.value).toLowerCase());
  }
  if (condition.op === "=") {
    return String(value || "") === String(condition.value);
  }
  if (condition.op === ">=") {
    return Number(value) >= Number(condition.value);
  }
  if (condition.op === ">") {
    return Number(value) > Number(condition.value);
  }
  if (condition.op === "<=") {
    return Number(value) <= Number(condition.value);
  }
  if (condition.op === "<") {
    return Number(value) < Number(condition.value);
  }
  return true;
}

function executeQuery(text) {
  const parsed = parseQuery(text);
  const results = students.filter((student) => parsed.conditions.every((condition) => matchesCondition(student, condition)));
  return {
    ...parsed,
    whereClause: toWhereClause(parsed.conditions),
    resultCount: results.length,
    results,
  };
}

module.exports = {
  students,
  fieldLabels,
  parseQuery,
  toWhereClause,
  executeQuery,
};
