from openai import OpenAI
from dotenv import load_dotenv
import os

# 加载 .env 文件
load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

print("=" * 50)
print("🤖 欢迎来到我的第一个 AI Agent")
print("输入【退出】即可结束程序")
print("=" * 50)

while True:
    question = input("\n你：")

    if question == "退出":
        print("🤖 AI：下次见！")
        break

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role": "system",
                "content": "你是一位专业、耐心的 AI 编程助手，擅长用中文回答问题。"
            },
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("\n🤖 AI：")
    print(response.choices[0].message.content)