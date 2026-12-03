# 第二章　LLM 的運作原理

## 2.1 從文字到數字
模型先用 tokenizer 將文字切成 Token，再把 Token 對應成 token ID。接著透過 Embedding 將 ID 映射成向量，交給神經網路運算。簡化流程：文字 → Token → ID → 向量 → 神經網路 → 下一個 Token 的機率。

## 2.2 神經網路與訓練
神經網路由可調整的數值參數組成。訓練時，模型產生預測，計算預測與目標之間的差異（Loss），再透過反向傳播與最佳化方法調整參數。
- Parameters：模型學習得到的數值。
- Loss：衡量預測錯誤程度。
- Gradient：Loss 對參數的變化方向。
- Optimizer：依梯度更新參數的方法。

## 2.3 Embedding
Embedding 把離散的 Token ID 映射成向量。模型在高維空間中學習文字表示，語意或使用情境相近的內容可能具有較接近的向量。

## 2.4 Transformer
Transformer 是現代許多 LLM 的重要架構。它透過 Attention，讓模型在處理某個 Token 時參考上下文其他 Token。簡化流程包括 Tokenization、Embedding、位置資訊、Transformer Blocks 與輸出層。

## 2.5 Attention
Attention 可以理解成「目前處理這個位置時，應該參考上下文哪些位置，以及參考多少」。
公式：Attention(Q,K,V) = softmax(QKᵀ / √dₖ)V
- Q（Query）：目前位置想尋找的資訊。
- K（Key）：各位置提供的索引特徵。
- V（Value）：各位置實際提供的內容。
- softmax：將分數轉成權重。

## 2.6 訓練與推論
Training 是調整模型參數的階段，通常需要大量資料與運算資源。Inference 是使用已訓練模型產生結果。使用 API 時，多數開發者是在使用供應商已訓練好的模型進行推論。

## 2.7 為什麼模型會答錯？
模型生成的是依據上下文與訓練形成的預測，不等於事實驗證。錯誤可能來自資料不足、問題不清楚、資訊過時或生成出看似合理但不正確的內容。重要答案應搭配可靠資料來源、工具查詢與人工檢查。

## 練習
1. Token ID 的用途是什麼？
2. Training 與 Inference 有什麼差別？
3. Attention 想解決什麼問題？
4. 為什麼不能把模型回答一律當成已驗證事實？

## 總結
LLM 將文字轉成 Token 與向量，再透過神經網路處理上下文。Transformer 的 Attention 是重要機制。