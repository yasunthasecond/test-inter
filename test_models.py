import os
from openai import OpenAI

key = "sk-41fbc91d01ab43daa8380f4bea5ff96b"

def test_alibaba_intl_models():
    client = OpenAI(api_key=key, base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1")
    
    models_to_test = ["deepseek-chat", "deepseek-reasoner", "qwen-plus", "qwen-max"]
    
    for model in models_to_test:
        try:
            res = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": "hi"}],
                max_tokens=5
            )
            print(f"Success with model {model}: {res.choices[0].message.content}")
            return True
        except Exception as e:
            print(f"Failed with model {model}: {e}")

test_alibaba_intl_models()
