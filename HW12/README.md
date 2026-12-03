# 從 LLM API 到 AI Agent：生成式 AI 系統開發實戰

本書以繁體中文、初學者友善的方式，從 LLM 基礎開始，逐步實作 API 呼叫、Chatbot、工具使用、RAG 與 Agent。主要程式語言為 Python 3.11+。

## 學習路線
1. 基礎知識（第 1～3 章）：AI、LLM、Transformer、Token 與 Context。
2. API 應用（第 4～8 章）：API Key、Prompt、Chatbot、Memory、Streaming 與 JSON。
3. Agent 核心（第 9～11 章）：Function Calling、Agent 架構、ReAct。
4. 進階整合（第 12～14 章）：RAG、MCP、Multi-Agent。
5. 整合專題（第 15 章）：完成 Personal AI Agent。

## 目錄
| 章節 | 主題 |
|---|---|
| [01](chapters/01-LLM基礎.md) | 認識 AI 與 LLM |
| [02](chapters/02-LLM運作原理.md) | LLM 運作原理 |
| [03](chapters/03-Token與Context.md) | Token 與 Context Window |
| [04](chapters/04-LLM-API.md) | LLM API |
| [05](chapters/05-Prompt-Engineering.md) | Prompt Engineering |
| [06](chapters/06-AI-Chatbot.md) | AI Chatbot |
| [07](chapters/07-Conversation-Memory.md) | 對話歷史與 Memory |
| [08](chapters/08-Streaming與JSON.md) | Streaming 與 JSON |
| [09](chapters/09-Function-Calling.md) | Function Calling |
| [10](chapters/10-AI-Agent.md) | AI Agent |
| [11](chapters/11-ReAct.md) | ReAct |
| [12](chapters/12-RAG.md) | RAG |
| [13](chapters/13-MCP.md) | MCP |
| [14](chapters/14-Multi-Agent.md) | Multi-Agent |
| [15](chapters/15-Final-Project.md) | Personal AI Agent 專題 |

## 快速開始（Windows PowerShell）
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

複製 .env.example 並改名為 .env，填入自己的金鑰與可用模型名稱：
```text
OPENAI_API_KEY=你的API金鑰
OPENAI_MODEL=你的可用模型名稱
```
執行：`python main.py`，輸入 exit 離開。\n\n執行本機工具測試：`python -m unittest discover -s tests`。

## 專題功能
- OpenAI Responses API 對話。
- Function Calling 加法工具。
- 本機 knowledge 資料夾關鍵字檢索。
- Agent 工具呼叫上限。
- 環境變數管理 API Key。

## 專案結構
```text
HW12/
├── README.md
├── SUMMARY.md
├── requirements.txt
├── .env.example
├── .gitignore
├── main.py
├── agent.py
├── tools.py
├── retrieval.py
├── knowledge/sample.txt
├── final-project/README.md
└── chapters/（01～15 共 15 章）
```

## 安全與隱私
API Key 只放在 .env 或秘密管理服務，不要推送到 GitHub。工具採白名單與參數驗證。寄信、付款、刪除、發布等外部副作用必須加入人工確認與權限檢查。本專題是教學範例，尚未包含正式服務所需的身份驗證、多使用者隔離與完整監控。

## 參考文件
- [OpenAI API：Text generation](https://developers.openai.com/api/docs/guides/text)
- [OpenAI API：Using tools](https://developers.openai.com/api/docs/guides/tools)
- [OpenAI API：Conversation state](https://developers.openai.com/api/docs/guides/conversation-state)
- [Model Context Protocol Python SDK](https://github.com/modelcontextprotocol/python-sdk)

Python 3.11+；OpenAI Python SDK；python-dotenv。模型名稱及 API 功能依帳戶權限與供應商文件為準。
