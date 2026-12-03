# 第十三章　MCP：Model Context Protocol

## 13.1 MCP 是什麼？
MCP（Model Context Protocol）是一種讓 AI 應用程式以一致方式連接外部工具、資料與提示內容的開放協定。它將模型如何推理與外部系統如何提供能力分開。

## 13.2 主要角色
- Host：承載 AI 功能的應用程式。
- Client：Host 中負責連線 MCP Server 的元件。
- Server：提供工具、資源或提示範本的服務。

常見能力：Tools 是可被呼叫的動作；Resources 是可讀取的資料；Prompts 是可重複使用的提示範本。

## 13.3 為什麼需要 MCP？
如果每個 AI 應用程式都為每個外部服務設計不同連接方式，整合與維護成本會提高。MCP 提供共同協定，讓支援 MCP 的 Host 能連接符合協定的 Server。

## 13.4 Python MCP Server 概念範例
MCP Python SDK 版本可能有 API 差異。以下是 SDK 文件中的簡潔 server 風格示意，正式使用前請依目前 SDK 版本確認匯入路徑、啟動方式與 Transport。
```python
from mcp.server import MCPServer

server = MCPServer("MathTools")

@server.tool()
def add(a: int, b: int) -> int:
    """將兩個整數相加。"""
    return a + b
```
安裝：pip install "mcp[cli]"

## 13.5 MCP 與 Function Calling
Function Calling 是模型 API 中描述及呼叫工具的機制；MCP 是 Host、Client 與 Server 之間提供工具及上下文的協定。兩者可以搭配：MCP Client 取得工具清單，應用程式再把可用工具提供給模型。

## 13.6 安全注意事項
只連接可信任的 MCP Server；檢查工具描述與權限範圍；不要把金鑰傳給不可信任 Server；對檔案、網路與資料庫操作設定限制；重要操作需使用者確認；工具輸出應視為外部不可信資料。

## 練習
設計課程查詢 MCP Server，提供查詢課程時間的工具。說明回傳欄位與避免未授權查詢的方法。

## 總結
MCP 提供 AI 應用程式與外部能力之間的標準化連接方式。它不是模型本身，也不會自動解決權限與安全問題。