import os
import requests
from openai import OpenAI

key = "sk-41fbc91d01ab43daa8380f4bea5ff96b"

def test_alibaba():
    try:
        client = OpenAI(api_key=key, base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")
        res = client.chat.completions.create(
            model="deepseek-v3",
            messages=[{"role": "user", "content": "hi"}],
            max_tokens=5
        )
        print("Alibaba Mainland Success:", res.choices[0].message.content)
        return True
    except Exception as e:
        print("Alibaba Mainland Failed:", e)
        return False

def test_alibaba_intl():
    try:
        client = OpenAI(api_key=key, base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1")
        res = client.chat.completions.create(
            model="deepseek-v3",
            messages=[{"role": "user", "content": "hi"}],
            max_tokens=5
        )
        print("Alibaba Intl Success:", res.choices[0].message.content)
        return True
    except Exception as e:
        print("Alibaba Intl Failed:", e)
        return False

def test_deepseek_official():
    try:
        client = OpenAI(api_key=key, base_url="https://api.deepseek.com/v1")
        res = client.chat.completions.create(
            model="deepseek-chat",
            messages=[{"role": "user", "content": "hi"}],
            max_tokens=5
        )
        print("DeepSeek Official Success:", res.choices[0].message.content)
        return True
    except Exception as e:
        print("DeepSeek Official Failed:", e)
        return False

if not test_alibaba():
    if not test_alibaba_intl():
        test_deepseek_official()
