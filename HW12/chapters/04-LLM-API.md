# 第四章　API 與第一次呼叫 LLM

## 4.1 API 的角色
API 是程式與服務溝通的介面。呼叫 LLM API 時，程式送出模型、指示與輸入，服務端執行推論，再回傳回應。API Key 用來識別與授權呼叫者，必須保密。

## 4.2 建立環境（Windows PowerShell）
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install openai python-dotenv
```
若 PowerShell 不允許啟用，可在命令提示字元使用 .venv\Scripts\activate.bat。

## 4.3 安全管理 API Key
在專案根目錄建立 .env：
```text
OPENAI_API_KEY=在這裡填入自己的金鑰
OPENAI_MODEL=請填入帳戶可使用的模型名稱
```
不要把真實金鑰放進 GitHub。若金鑰不小心公開，應立即撤銷並重新建立。

## 4.4 第一支 Python 程式
建立 first_call.py：
```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL")

if not api_key:
    raise ValueError("找不到 OPENAI_API_KEY，請檢查 .env 檔案。")
if not model:
    raise ValueError("請在 .env 設定 OPENAI_MODEL。")

client = OpenAI(api_key=api_key)
response = client.responses.create(
    model=model,
    input="請用三句話介紹什麼是大型語言模型。"
)
print(response.output_text)
```
執行：python first_call.py

本書使用 Responses API 作為新專案主要示範介面。模型名稱、可用功能與帳戶權限會隨服務而異，請填入帳戶實際可用的模型。

## 4.5 常見錯誤
- Authentication error：金鑰錯誤、失效或未載入。
- Rate limit：請求頻率或使用額度受限。
- Model not found：模型名稱錯誤或帳戶無權使用。
- Network error：網路、代理或防火牆問題。
- ModuleNotFoundError：套件安裝到不同 Python 環境。

先確認虛擬環境已啟用，再執行 python -m pip show openai 檢查套件。

## 4.6 開發原則
保護金鑰、處理錯誤、避免無限制重試、記錄必要請求資訊但不記錄敏感資料，並設定預算與用量監控。

## 練習
1. API Key 為什麼不能放進公開程式碼？
2. .env 與 .gitignore 各有什麼用途？
3. 如何確認套件安裝在哪個 Python 環境？

## 總結
本章完成 Python 呼叫模型 API 的基本流程。