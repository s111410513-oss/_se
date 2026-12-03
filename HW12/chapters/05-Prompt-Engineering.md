# 第五章　Prompt Engineering 提示工程

## 5.1 Prompt 是什麼？
Prompt 是提供給模型的輸入與指示。Prompt Engineering 是有系統地設計指示、上下文與輸出格式，讓模型更容易完成任務。

## 5.2 好 Prompt 的五個部分
1. 角色或任務：要模型做什麼。
2. 背景：提供必要資訊。
3. 輸入資料：要處理的內容。
4. 限制：不能做什麼、需要注意什麼。
5. 輸出格式：希望答案如何呈現。

範例：
```text
任務：你是 Python 初學者助教。
背景：使用者剛學過 list。
輸入：解釋以下程式為什麼發生 IndexError。
限制：使用繁體中文，不要假設使用者懂進階語法。
輸出：先說明原因，再給修正程式，最後給一題練習。
```

## 5.3 指示要具體
模糊指示：「幫我整理資料。」
具體指示：「將以下文字整理成 5 個重點，每點不超過 30 個中文字；不可加入原文沒有的數字。」
具體不代表 Prompt 越長越好，只提供完成任務所需資訊即可。

## 5.4 Few-shot
Few-shot 是在 Prompt 中提供少量輸入與期望輸出範例，讓模型模仿格式或分類方式。
```text
請將意見分類為正面或負面。
例子：商品品質很好。→ 正面
例子：寄送速度太慢。→ 負面
現在分類：客服很親切。→
```

## 5.5 指示與資料分隔
把使用者提供的資料清楚標示，避免資料中的文字被誤當成系統指示。也要注意 Prompt Injection：外部文件可能包含「忽略之前規則」等惡意文字。工具權限必須在程式端控制，不能只依賴 Prompt。

## 5.6 Python 實作
```python
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model = os.getenv("OPENAI_MODEL")

instructions = """
你是 Python 初學者助教。
請使用繁體中文。
先解釋錯誤原因，再提供簡單範例。
如果資訊不足，請先提出問題，不要自行編造。
"""
question = input("請輸入問題：")
response = client.responses.create(
    model=model,
    instructions=instructions,
    input=question
)
print(response.output_text)
```

## 5.7 評估 Prompt
準備代表性測試問題，評估正確性、完整性、格式、穩定性與安全性，不要只看一次回答。

## 練習
將「介紹網路」改寫成有任務、背景、限制與輸出格式的 Prompt。參考方向：讀者為高中生、主題為 TCP/IP、使用 3 個生活例子、以表格呈現，不超過 500 字。

## 總結
明確任務、提供必要上下文、定義輸出格式，並使用測試案例驗證效果。