# 第八章　Streaming 串流輸出與 JSON 結構化回應

## 8.1 Streaming 是什麼？
一般請求通常等模型完成後才一次取得完整回應。Streaming 讓應用程式逐步接收輸出，適合聊天介面或較長生成任務。

## 8.2 Python 串流範例
```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model = os.getenv("OPENAI_MODEL")

stream = client.responses.create(
    model=model,
    input="用繁體中文解釋什麼是 API，列出三個重點。",
    stream=True
)
for event in stream:
    if event.type == "response.output_text.delta":
        print(event.delta, end="", flush=True)
print()
```
不同 SDK 版本與事件型別可能有所差異，請以目前 SDK 文件為準。

## 8.3 JSON 結構化輸出
當程式需要讀取模型結果，純文字不夠穩定。可使用模型支援的 Structured Outputs 或 JSON Schema 模式，並在程式端驗證資料。

Python JSON 解析示範：
```python
import json
text = '{"task": "study", "minutes": 30}'
data = json.loads(text)
print(data["task"])
print(data["minutes"])
```

## 8.4 驗證資料
即使輸出是 JSON，也要檢查必要欄位、型別、數值範圍、字串長度與額外欄位。不要把模型輸出直接當成可信任資料。

## 練習
設計任務 JSON，包含 title、priority、deadline 三個欄位，並寫出 Python 檢查程式。

## 總結
Streaming 改善等待體驗；結構化輸出讓程式更容易處理模型結果。兩者都需要錯誤處理與資料驗證。