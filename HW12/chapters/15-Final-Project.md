# 第十五章　專題：Personal AI Agent

## 15.1 專題目標
完成一個可在終端機執行的個人 AI Agent。它能與使用者對話、使用加法工具、檢索本機知識文件，並在工具循環中產生回答。

## 15.2 功能
- 使用 OpenAI Responses API。
- 以環境變數讀取 API Key 與模型名稱。
- 支援加法工具呼叫。
- 支援本機 TXT 文件簡易檢索。
- 設定最大工具呼叫次數。
- 使用 previous_response_id 延續目前工作階段的對話，並以 /reset 清除。
- 提供退出指令。

## 15.3 安裝與執行
在 HW12 根目錄建立虛擬環境，安裝 requirements.txt，設定 .env，再執行：
```powershell
python -m pip install -r requirements.txt
python main.py
```

## 15.4 系統架構
```mermaid
flowchart TD
 U[使用者] --> M[main.py]
 M --> A[Agent Loop]
 A --> L[LLM Responses API]
 L -->|function call| T[工具白名單]
 T --> C[計算 / 文件檢索]
 C --> A
 L -->|文字回答| U
```

## 15.5 測試方式
1. 啟動程式，輸入一般問題，確認能取得文字回應。
2. 輸入「請計算 25 加 17」，觀察是否呼叫加法工具。
3. 在 knowledge/ 放入文字文件，再詢問文件內資訊。
4. 試著輸入空白訊息、/reset 與 exit，確認清除對話功能。
5. 暫時移除 API Key，確認程式能提供清楚錯誤訊息。
6. 測試工具呼叫上限，確認 Agent 不會無限循環。

## 15.6 已知限制
文件檢索是簡易關鍵字比對，不是向量語意搜尋；對話狀態透過 API 回應識別碼在目前程式工作階段延續，關閉程式後不會在本機保存；範例只包含低風險計算與本機文件檢索，不會自動寄信、付款或刪除檔案；模型名稱與 API 權限依使用者帳戶而定。這是教學基礎版，不是具有完整身份驗證與多使用者隔離的正式服務。

## 15.7 延伸方向
加入 SQLite 持久化、Embedding 與向量資料庫、MCP Client、FastAPI、使用者登入、權限、審計日誌與自動化測試。

## 總結
本書從 LLM 基礎一路走到工具呼叫與 Agent 控制循環。專題示範模型、工具、知識檢索與狀態如何協作。真正可部署的 Agent 還需要權限管理、測試、監控與安全設計。