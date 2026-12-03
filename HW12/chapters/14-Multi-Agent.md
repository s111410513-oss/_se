# 第十四章　Multi-Agent 與 Agent Framework

## 14.1 Multi-Agent 是什麼？
Multi-Agent 系統由多個具有不同任務角色的 Agent 協作完成工作。例如研究 Agent 蒐集資料，分析 Agent 比較資料，寫作 Agent 整理報告。

## 14.2 常見架構
- Supervisor：主管 Agent 分派任務並整合結果。
- Pipeline：依固定順序把結果交給下一個 Agent。
- Parallel：多個 Agent 同時處理可獨立的子任務。
- Handoff：一個 Agent 將控制權交給另一個 Agent。

## 14.3 架構示意
```mermaid
flowchart TD
 U[使用者目標] --> S[Supervisor]
 S --> R[研究 Agent]
 S --> A[分析 Agent]
 R --> S
 A --> S
 S --> W[寫作 Agent]
 W --> S
 S --> O[最終結果]
```

## 14.4 何時需要多代理人？
只有在任務確實可以拆分、角色有清楚邊界、協作結果比單一 Agent 更好時才值得使用。多 Agent 會增加 API 成本、延遲、錯誤傳遞與除錯難度。

## 14.5 Framework 的用途
Agent Framework 可協助管理流程、狀態、工具、重試與多步驟執行。常見方向包含 LangGraph、OpenAI Agents SDK 等。選擇時考慮狀態持久化、人工介入、工具相容性、測試追蹤與版本維護。先用一般 Python 函式理解流程，再選擇框架。

## 14.6 測試 Multi-Agent
為每個 Agent 定義輸入、輸出與責任。測試單一 Agent 後，再測試整體協作。也要測試 Agent 失敗、回傳空值、超時或產生不可信內容時，Supervisor 是否能安全處理。

## 練習
為「規劃兩天一夜旅行」設計三個 Agent 角色，定義每個角色的輸入、輸出與限制。

## 總結
Multi-Agent 能將複雜任務拆分，但不是越多 Agent 越好。角色清楚、狀態可追蹤、失敗可恢復才是關鍵。