# 第十一章　ReAct：Reasoning、Acting 與 Observation

## 11.1 ReAct 概念
ReAct 是將推理（Reasoning）與行動（Acting）交替結合的一種 Agent 設計思路。系統根據目前資訊選擇行動，再觀察工具回傳結果，接著決定下一步。

## 11.2 三個階段
- Reason：分析目前任務與可採取的下一步。
- Act：呼叫允許的工具。
- Observation：接收工具結果，更新任務狀態。

## 11.3 範例流程
目標：「計算 12 加 30，並用一句話解釋結果。」
1. Reason：需要計算工具。
2. Act：呼叫 add_numbers(12, 30)。
3. Observation：工具回傳 42。
4. Reason：已取得結果，不需更多工具。
5. Final：回答「12 加 30 等於 42。」

## 11.4 偽程式碼
```python
while not finished:
    action = model_decides(current_state)
    if action.type == "tool":
        result = run_allowed_tool(action)
        current_state = update_state(current_state, result)
    elif action.type == "final":
        finished = True
        answer = action.content
```
這是概念示意，model_decides 並不是現成 Python 函式。

## 11.5 控制循環
Agent 可能反覆呼叫工具或陷入循環。實務上必須設定最大步數、單次工具逾時、工具白名單、參數驗證，以及失敗後停止或人工接手條件。

## 11.6 可觀察性
記錄每一步的工具名稱、輸入摘要、執行時間、成功或失敗狀態，以及最終結果。避免把密碼、金鑰或個人敏感資料寫進日誌。

## 練習
如果 Agent 已經呼叫同一工具 5 次仍無法完成任務，你會如何處理？

## 總結
ReAct 的核心是分析—行動—觀察的循環。控制步數、權限與錯誤處理，是可用 Agent 的必要條件。