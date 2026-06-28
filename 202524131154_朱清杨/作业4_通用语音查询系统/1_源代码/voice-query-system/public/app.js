const queryText = document.querySelector("#queryText");
const queryBtn = document.querySelector("#queryBtn");
const voiceBtn = document.querySelector("#voiceBtn");
const stopBtn = document.querySelector("#stopBtn");
const recognizedText = document.querySelector("#recognizedText");
const keywords = document.querySelector("#keywords");
const whereClause = document.querySelector("#whereClause");
const resultCount = document.querySelector("#resultCount");
const resultBody = document.querySelector("#resultBody");
const speechTip = document.querySelector("#speechTip");

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
let recognition = null;

if (SpeechRecognition) {
  recognition = new SpeechRecognition();
  recognition.lang = "zh-CN";
  recognition.interimResults = true;
  recognition.continuous = false;

  recognition.onstart = () => {
    speechTip.textContent = "正在识别语音，请说出查询条件。";
    voiceBtn.disabled = true;
  };

  recognition.onresult = (event) => {
    const text = Array.from(event.results)
      .map((result) => result[0].transcript)
      .join("");
    queryText.value = text;
    if (event.results[event.results.length - 1].isFinal) {
      runQuery();
    }
  };

  recognition.onerror = (event) => {
    speechTip.textContent = `语音识别失败：${event.error}。可以直接输入文本查询。`;
    voiceBtn.disabled = false;
  };

  recognition.onend = () => {
    voiceBtn.disabled = false;
    if (!queryText.value.trim()) {
      speechTip.textContent = "语音识别已结束，未获取到文本。可以再次识别或手动输入。";
    }
  };
} else {
  speechTip.textContent = "当前浏览器不支持 Web Speech API，请使用 Chrome 或 Edge，或直接输入文本查询。";
  voiceBtn.disabled = true;
}

voiceBtn.addEventListener("click", () => {
  if (recognition) {
    recognition.start();
  }
});

stopBtn.addEventListener("click", () => {
  if (recognition) {
    recognition.stop();
  }
});

queryBtn.addEventListener("click", runQuery);

document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => {
    queryText.value = button.dataset.example;
    runQuery();
  });
});

async function runQuery() {
  const text = queryText.value.trim();
  const response = await fetch("/api/query", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text }),
  });
  const data = await response.json();
  recognizedText.textContent = data.rawText || "-";
  keywords.textContent = data.keywords.length ? data.keywords.join("、") : "未抽取到限定关键词";
  whereClause.textContent = data.whereClause;
  resultCount.textContent = `共查询到 ${data.resultCount} 条记录`;
  renderRows(data.results);
}

function renderRows(rows) {
  if (!rows.length) {
    resultBody.innerHTML = `<tr><td class="empty" colspan="8">暂无匹配结果</td></tr>`;
    return;
  }
  resultBody.innerHTML = rows
    .map((row) => `
      <tr>
        <td>${escapeHtml(row.studentNo)}</td>
        <td>${escapeHtml(row.name)}</td>
        <td>${escapeHtml(row.className)}</td>
        <td>${escapeHtml(row.researchDirection)}</td>
        <td>${escapeHtml(row.advisor)}</td>
        <td>${escapeHtml(row.project)}</td>
        <td>${escapeHtml(String(row.credits))}</td>
        <td><span class="status">${escapeHtml(row.status)}</span></td>
      </tr>
    `)
    .join("");
}

function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

runQuery();
