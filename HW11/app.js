const limits = { vibration: 5, temperature: 45, displacement: 10, stress: 200 };
const history = Array.from({ length: 12 }, (_, i) => 1.7 + Math.random() * 1.8);
const $ = (id) => document.getElementById(id);
let readings = { vibration: 2.4, temperature: 28.6, displacement: 4.2, stress: 126 };

function statusFor(key, value) {
  const ratio = value / limits[key];
  return ratio >= 0.9 ? "danger" : ratio >= 0.7 ? "warning" : "normal";
}
function updateMetric(key, value) {
  readings[key] = value;
  $(key).textContent = value.toFixed(key === "stress" ? 0 : 1);
  const status = statusFor(key, value);
  const statusEl = $(key + "Status");
  statusEl.className = "status " + status;
  statusEl.textContent = status === "danger" ? "異常警告" : status === "warning" ? "注意" : "正常";
  $(key + "Meter").style.width = Math.min(100, value / limits[key] * 100) + "%";
  $(key + "Meter").style.background = status === "danger" ? "var(--red)" : status === "warning" ? "var(--yellow)" : "var(--cyan)";
}
function addLog(label, value, status, note) {
  const row = document.createElement("tr");
  const time = new Date().toLocaleTimeString("zh-TW", { hour12: false });
  const stateText = status === "danger" ? "異常警告" : status === "warning" ? "注意" : "正常";
  row.innerHTML = `<td>${time}</td><td>${label}</td><td>${value}</td><td><span class="status ${status}">${stateText}</span></td><td>${note}</td>`;
  $("logBody").prepend(row);
  while ($("logBody").children.length > 8) $("logBody").lastElementChild.remove();
}
function drawChart() {
  const canvas = $("trendChart");
  const rect = canvas.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  canvas.width = rect.width * dpr;
  canvas.height = rect.height * dpr;
  const ctx = canvas.getContext("2d");
  ctx.scale(dpr, dpr);
  const w = rect.width, h = rect.height;
  const pad = { left: 32, right: 12, top: 12, bottom: 25 };
  const chartW = w - pad.left - pad.right, chartH = h - pad.top - pad.bottom;
  ctx.font = "10px DM Mono, monospace";
  ctx.strokeStyle = "#20364c";
  ctx.fillStyle = "#7890a7";
  ctx.lineWidth = 1;
  for (let i = 0; i <= 4; i++) {
    const y = pad.top + chartH * i / 4;
    ctx.beginPath(); ctx.moveTo(pad.left, y); ctx.lineTo(w - pad.right, y); ctx.stroke();
    ctx.fillText((5 - i).toString(), 8, y + 3);
  }
  const points = history.map((v, i) => ({ x: pad.left + chartW * i / (history.length - 1), y: pad.top + chartH * (1 - v / 5) }));
  const gradient = ctx.createLinearGradient(0, pad.top, 0, h);
  gradient.addColorStop(0, "rgba(75,213,232,.22)"); gradient.addColorStop(1, "rgba(75,213,232,0)");
  ctx.beginPath(); points.forEach((p, i) => i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y));
  ctx.lineTo(points[points.length - 1].x, pad.top + chartH); ctx.lineTo(points[0].x, pad.top + chartH); ctx.closePath(); ctx.fillStyle = gradient; ctx.fill();
  ctx.beginPath(); points.forEach((p, i) => i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y));
  ctx.strokeStyle = "#4bd5e8"; ctx.lineWidth = 2; ctx.stroke();
  points.forEach(p => { ctx.beginPath(); ctx.arc(p.x, p.y, 3, 0, Math.PI * 2); ctx.fillStyle = "#4bd5e8"; ctx.fill(); });
  ctx.fillStyle = "#7890a7";
  ["-11","-9","-7","-5","-3","-1","NOW"].forEach((t, i) => ctx.fillText(t, pad.left + chartW * i / 6 - 7, h - 5));
}
function refreshData() {
  const ranges = {
    vibration: [1.2, 6.2], temperature: [24, 48],
    displacement: [2, 12], stress: [90, 220]
  };
  Object.entries(ranges).forEach(([key, range]) => {
    const value = range[0] + Math.random() * (range[1] - range[0]);
    updateMetric(key, value);
    const status = statusFor(key, value);
    const labels = { vibration: "結構振動", temperature: "橋面溫度", displacement: "結構位移", stress: "材料應力" };
    const units = { vibration: "mm/s", temperature: "°C", displacement: "mm", stress: "MPa" };
    addLog(labels[key], value.toFixed(1) + " " + units[key], status, status === "danger" ? "超過警戒門檻，請安排檢查" : status === "warning" ? "接近警戒門檻，持續觀察" : "數據位於正常範圍");
  });
  history.push(readings.vibration);
  history.shift();
  drawChart();
  $("lastUpdated").textContent = "最後更新：" + new Date().toLocaleTimeString("zh-TW", { hour12: false });
}
$("refreshBtn").addEventListener("click", refreshData);
window.addEventListener("resize", drawChart);
updateMetric("vibration", readings.vibration);
updateMetric("temperature", readings.temperature);
updateMetric("displacement", readings.displacement);
updateMetric("stress", readings.stress);
$("lastUpdated").textContent = "最後更新：" + new Date().toLocaleTimeString("zh-TW", { hour12: false });
addLog("系統初始化", "—", "normal", "監測平台已啟動");
drawChart();
