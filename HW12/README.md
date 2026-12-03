# 從 LLM API 到 AI Agent：生成式 AI 系統開發實戰

> 從大型語言模型、API、Prompt Engineering，到能使用工具與記憶完成任務的 AI Agent。

## 本書簡介

本書以初學者能夠理解的方式，逐步介紹如何從零開始建構 LLM 應用程式，最後完成一個具有工具呼叫、對話記憶、知識檢索與任務規劃能力的 AI Agent。

主要使用 Python 示範，程式碼會盡量保持清楚、可執行，並說明每個重要步驟。

## 學習目標

完成本書後，你將能夠：

1. 說明 AI、機器學習、深度學習與 LLM 的關係。
2. 理解 Token、Context Window、模型輸入與輸出。
3. 使用 LLM API 建立自己的 AI 程式。
4. 設計 Prompt、管理對話歷史與處理串流輸出。
5. 使用 Function Calling 讓模型呼叫程式工具。
6. 理解 Agent 的規劃、執行、觀察與迭代流程。
7. 使用 RAG、Memory 與 MCP 擴充 Agent。
8. 整合上述技術完成個人 AI Agent 專題。

## 章節目錄

| 章節 | 主題 |
|---|---|
| 01 | 認識人工智慧與大型語言模型（LLM） |
| 02 | LLM 的運作原理 |
| 03 | Token、Context Window 與模型參數 |
| 04 | API 與第一次呼叫 LLM |
| 05 | Prompt Engineering 提示工程 |
| 06 | 建立 AI Chatbot |
| 07 | 對話歷史與上下文管理 |
| 08 | Streaming 串流輸出與 JSON 結構化回應 |
| 09 | Function Calling 與 Tool Use |
| 10 | 從 Chatbot 到 AI Agent |
| 11 | ReAct：Reasoning、Acting 與 Observation |
| 12 | Memory 與 RAG 知識檢索 |
| 13 | MCP：Model Context Protocol |
| 14 | Multi-Agent 與 Agent Framework |
| 15 | 專題：從零打造 Personal AI Agent |

## 建議學習環境

- Python 3.11 或更新版本
- Visual Studio Code 或 Jupyter Notebook
- Git
- 可使用的 LLM API Key
- Windows、macOS 或 Linux

## 專案資料夾

```text
HW12/
├── README.md
├── SUMMARY.md
├── requirements.txt
├── chapters/
│   ├── 01-LLM基礎.md
│   ├── 02-LLM運作原理.md
│   ├── 03-Token與Context.md
│   ├── 04-LLM-API.md
│   ├── 05-Prompt-Engineering.md
│   ├── 06-AI-Chatbot.md
│   ├── 07-Conversation-Memory.md
│   ├── 08-Streaming與JSON.md
│   ├── 09-Function-Calling.md
│   ├── 10-AI-Agent.md
│   ├── 11-ReAct.md
│   ├── 12-RAG.md
│   ├── 13-MCP.md
│   ├── 14-Multi-Agent.md
│   └── 15-Final-Project.md
└── final-project/
    ├── main.py
    ├── config.py
    ├── tools/
    ├── memory/
    └── knowledge/
```

## 學習方式

每章依序包含學習目標、觀念說明、架構圖或流程、程式實作、常見錯誤、練習題與本章總結。建議先理解範例，再親自執行與修改程式，不要只複製程式碼。

## 安全提醒

API Key 是個人憑證，不要直接寫進公開的 GitHub 程式碼，也不要把金鑰貼到截圖或公開訊息中。本書會使用環境變數與 `.env` 檔案管理金鑰，並提醒不要提交含有真實金鑰的檔案。

## 進度

- [x] 建立全書架構
- [x] 第一章：認識 AI 與 LLM
- [ ] 第二章至第十五章
- [ ] 完成專題程式與測試
- [ ] 整理安裝說明與完整操作文件
