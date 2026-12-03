from dotenv import load_dotenv
from agent import run_agent, reset_conversation


def main():
    load_dotenv()
    print("Personal AI Agent")
    print("輸入 exit 結束；輸入 /reset 清除目前對話。")

    while True:
        question = input("\n你：").strip()

        if question.lower() in ("exit", "quit"):
            print("再見！")
            break

        if question == "/reset":
            reset_conversation()
            print("已清除目前工作階段的對話。")
            continue

        if not question:
            print("請輸入問題。")
            continue

        try:
            answer = run_agent(question)
            print("\nAI：", answer)
        except Exception as error:
            print("\n發生錯誤：", error)
            print("請檢查 API Key、模型名稱、網路與 API 使用權限。")


if __name__ == "__main__":
    main()
