const path = require("path");
const express = require("express");
const { executeQuery, students } = require("./queryEngine");

const app = express();
const port = Number(process.env.PORT || 3004);

app.use(express.json());
app.use(express.static(path.join(__dirname, "..", "public")));

app.get("/api/students", (req, res) => {
  res.json({ data: students });
});

app.post("/api/query", (req, res) => {
  const text = req.body?.text || "";
  res.json(executeQuery(text));
});

app.listen(port, () => {
  console.log(`Voice query system is running at http://localhost:${port}`);
});
