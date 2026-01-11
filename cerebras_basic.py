from cerebras.cloud.sdk import Cerebras

client = Cerebras(
    api_key="TU KEY"
)

completion = client.chat.completions.create(
    messages=[{"role":"user","content":"Hola"}],
    model="gpt-oss-120b",
    max_completion_tokens=1024,
    temperature=0.2,
    top_p=1,
    stream=False
)

print(completion.choices[0].message.content)