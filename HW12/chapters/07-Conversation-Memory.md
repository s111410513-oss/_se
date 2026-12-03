# 第七章　對話歷史與 Memory

## 7.1 Context 與 Memory 不同
Context 是模型目前這次請求能看到的資訊；Memory 是應用程式刻意保存、之後可能再次使用的資訊。對話歷史可以作為 Context 的來源，但不是所有歷史都應永久保存。

## 7.2 三種常見記憶
- 短期記憶：最近幾輪對話。
- 摘要記憶：把較長對話濃縮成重點。
- 長期記憶：使用者明確允許保存的偏好或專案資料。

## 7.3 SQLite 保存對話
SQLite 是 Python 內建支援的輕量資料庫：
```python
import sqlite3

connection = sqlite3.connect("chat.db")
cursor = connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

role = "user"
content = "我正在學習 Python。"
cursor.execute(
    "INSERT INTO messages (role, content) VALUES (?, ?)",
    (role, content)
)
connection.commit()

cursor.execute("SELECT role, content FROM messages ORDER BY id")
for row in cursor.fetchall():
    print(row)
connection.close()
```
使用 ? 參數化 SQL，避免把使用者文字直接拼接進 SQL 指令。

## 7.4 記憶管理流程
1. 收到訊息。
2. 判斷哪些內容值得保存。
3. 取得使用者同意，尤其是個人資料。
4. 寫入資料庫。
5. 新對話時只讀取相關記憶。
6. 提供檢視、更正與刪除機制。

不要保存密碼、API Key 等秘密。避免蒐集完成任務不需要的個人資料。

## 7.5 摘要與遺忘
對話太長時可以先產生摘要，再將摘要與最近幾輪訊息提供給模型。摘要可能遺漏細節，因此重要資訊應保留原始來源或讓使用者確認。刪除時也要檢查資料庫、備份、快取與日誌。

## 練習
設計學生讀書助理的記憶欄位，哪些資訊適合保存？哪些不適合？

## 總結
Memory 不是無限制記住所有事情，而是有目的、有權限、有期限地保存必要資訊，並在適當時機取回。