# 第九章　Function Calling 與 Tool Use

## 9.1 為什麼需要工具？
LLM 擅長語言推理與生成，但不一定能取得即時資料或執行外部動作。工具讓模型提出結構化操作要求，再由應用程式執行真正的程式函式。

## 9.2 工具呼叫流程
1. 開發者向模型描述可用工具及參數。
2. 模型判斷是否需要工具。
3. 模型回傳工具名稱與參數。
4. 後端驗證參數並執行對應函式。
5. 後端把工具結果交回模型。
6. 模型根據結果產生最終回答。

工具執行權在你的程式，不在模型。不可直接執行模型生成的任意 Python 或 Shell 指令。

## 9.3 安全的本機工具
```python
def add_numbers(a, b):
    if isinstance(a, bool) or isinstance(b, bool):
        raise ValueError("不接受布林值")
    if not isinstance(a, (int, float)):
        raise ValueError("a 必須是數字")
    if not isinstance(b, (int, float)):
        raise ValueError("b 必須是數字")
    return a + b

print(add_numbers(10, 20))
```

## 9.4 Function Tool
工具定義包含名稱、用途說明與 JSON Schema 參數。模型回傳 function call 時，應用程式解析參數、檢查工具是否在白名單內，再呼叫對應函式。執行結果以 function_call_output 形式交回模型。最終專題的 agent.py 提供完整範例。

## 9.5 安全原則
- 工具白名單：只允許事先定義的工具。
- 參數驗證：檢查型別、長度、範圍。
- 權限最小化：工具只拿到完成任務所需權限。
- 高風險操作需確認：例如寄信、付款、刪除檔案。
- 設定呼叫次數與逾時限制。
- 記錄工具名稱、執行時間與結果狀態，避免記錄敏感內容。

## 練習
設計 get_student_score(student_id) 工具。它需要哪些參數驗證？哪些資料不能任意提供給模型？

## 總結
Function Calling 是模型提出工具請求、應用程式執行工具、再將結果回傳模型的協作流程。安全性必須由程式端落實。