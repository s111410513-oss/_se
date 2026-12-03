# 第十二章　Memory 與 RAG 知識檢索

## 12.1 RAG 是什麼？
RAG 是 Retrieval-Augmented Generation，中文常稱檢索增強生成。它先從外部知識來源找出相關內容，再把檢索結果提供給模型作答。

## 12.2 RAG 流程
```mermaid
flowchart TD
 A[文件] --> B[切分 Chunk]
 B --> C[建立索引或 Embedding]
 C --> D[知識庫]
 E[使用者問題] --> F[檢索相關內容]
 D --> F
 F --> G[把內容與問題交給 LLM]
 G --> H[回答並標示來源]
```

## 12.3 Chunking
文件通常切成較小區塊（Chunk），以便搜尋與控制上下文長度。切分太大會帶入太多無關內容；切分太小則可能失去上下文。可依段落、標題或固定長度切分，並適度保留重疊區域。

## 12.4 Embedding 與向量搜尋
Embedding 模型把文字轉成向量。向量資料庫可以依照向量距離或相似度，找出與問題語意接近的文件片段。常見還會搭配關鍵字搜尋、Metadata 過濾與重排序。

## 12.5 最小檢索示範
最終專題使用簡單關鍵字重疊做本機文件檢索，讓初學者不需先安裝向量資料庫即可理解 RAG：
```python
def retrieve(question, documents, top_k=3):
    words = set(question.lower().split())
    scored = []
    for document in documents:
        doc_words = set(document.lower().split())
        score = len(words & doc_words)
        scored.append((score, document))
    scored.sort(key=lambda item: item[0], reverse=True)
    return [doc for score, doc in scored[:top_k] if score > 0]
```
這不是語意向量搜尋，也不適合正式大型知識庫；它只示範先檢索，再生成的概念。

## 12.6 RAG 品質問題
找不到答案可能是檢索內容不相關或文件未收錄；找到錯誤段落可能是切分、索引或排序品質不佳；模型可能亂補；文件也可能過期。檢索時還必須依使用者權限過濾文件。應要求模型在資料不足時明確表示不知道，並在回答中提供可追溯來源。

## 練習
為學校課程規章建立 RAG 知識庫，列出文件清理、切分、檢索、回答與來源標示的步驟。

## 總結
RAG 讓模型回答時能參考外部資料。它不會自動保證正確，檢索品質、來源權限與引用驗證都很重要。