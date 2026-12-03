# 第六章　建立 AI Chatbot

## 6.1 Chatbot 的組成
最簡單的 Chatbot 包含使用者輸入、後端程式、LLM API 與回應顯示。要讓它多輪對話，程式還必須管理上下文。

## 6.2 互動式 Chatbot
```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model = os.getenv("OPENAI_MODEL")

print("AI 聊天室，輸入 exit 結束。")
while True:
    question = input("你：").strip()
    if question.lower() == "exit":
        print("聊天結束。")
        break
    if not question:
        print("請先輸入內容。")
        continue

    response = client.responses.create(model=model, input=question)
    print("AI：", response.output_text)
```
這個版本每次只送出當前問題，因此模型不一定知道上一輪對話。

## 6.3 加入對話狀態
Responses API 可透過 previous_response_id 延續前一個回應的上下文：
```python
previous_response_id = None
while True:
    question = input("你：").strip()
    if question.lower() == "exit":
        break
    params = {"model": model, "input": question}
    if previous_response_id:
        params["previous_response_id"] = previous_response_id
    response = client.responses.create(**params)
    previous_response_id = response.id
    print("AI：", response.output_text)
```
請確認 API 的資料保留與隱私設定符合應用需求。也可自行管理必要對話項目。

## 6.4 前端與後端
前端負責顯示訊息與接收輸入；後端負責驗證使用者、管理 API Key、呼叫模型；資料層保存必要設定與對話資料。絕對不要把 API Key 放在瀏覽器 JavaScript 或公開前端程式碼中。

## 6.5 使用者體驗
顯示模型回應狀態、提供停止操作、對 API 錯誤顯示易懂訊息、告知資料保存方式，並限制輸入長度與請求頻率。

## 練習
1. 為什麼單輪 Chatbot 無法自然接續前文？
2. 為什麼 API Key 不應放在前端？
3. 清除對話時，需要清除哪些狀態？

## 總結
Chatbot 是模型 API 外圍的應用程式。多輪聊天需要管理對話狀態，並由可信任的後端保護金鑰。