# 全書導讀與學習地圖

本書的主線是：先學會「使用模型」，再學會「讓模型使用工具」，最後學會「讓模型依照目標規劃並執行任務」。

## 核心概念地圖

```mermaid
flowchart TD
    A[人工智慧 AI] --> B[機器學習]
    B --> C[深度學習]
    C --> D[大型語言模型 LLM]
    D --> E[LLM API]
    E --> F[AI Chatbot]
    F --> G[Tool Calling]
    G --> H[AI Agent]
    H --> I[Memory 與 RAG]
    H --> J[Planning 與 ReAct]
    H --> K[MCP 與外部工具]
```

## 建議學習順序

1. 第 1～3 章：建立 LLM 基礎知識。
2. 第 4～8 章：學會呼叫 API，並完成可持續對話的 Chatbot。
3. 第 9～11 章：讓模型使用工具，理解 Agent 的工作循環。
4. 第 12～14 章：加入知識庫、記憶、MCP 與多代理人架構。
5. 第 15 章：整合成可執行的專題。

## 最重要的觀念

一般 Chatbot 主要負責接收訊息並產生回答；Agent 則會根據目標選擇工具、執行動作、觀察結果，必要時再採取下一步。

可以用下列概念式理解 Agent 的常見組成：

`Agent ≈ LLM + Instructions + Tools + State/Memory + Control Loop`

這是方便學習的概念模型，不是所有 Agent 都必須使用完全相同的架構。
