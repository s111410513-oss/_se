# 全書導讀與學習地圖

本書主線：先學會使用模型，再學會讓模型使用工具，最後學會讓模型依照目標規劃並執行任務。

~~~mermaid
flowchart TD
 A[AI] --> B[Machine Learning]
 B --> C[Deep Learning]
 C --> D[LLM]
 D --> E[LLM API]
 E --> F[Chatbot]
 F --> G[Function Calling]
 G --> H[Agent]
 H --> I[RAG / Memory]
 H --> J[Planning / ReAct]
 H --> K[MCP / Multi-Agent]
~~~

## 學習順序
- 第 1～3 章：建立 LLM 基礎。
- 第 4～8 章：呼叫 API，建立 Chatbot。
- 第 9～11 章：工具呼叫與 Agent 控制循環。
- 第 12～14 章：RAG、MCP 與多代理人。
- 第 15 章：完成 Personal AI Agent 專題。

## 核心概念
Agent ≈ Model + Instructions + Tools + State/Memory + Control Loop

這是教學用概念式，不是所有 Agent 必須遵循的唯一架構。
