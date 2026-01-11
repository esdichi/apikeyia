from groq import Groq

client = Groq(api_key="TU KEY",)

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
      {
        "role": "user",
        "content": "devuelve un fichero json con una lista de 5 peliculas de ciencia ficcion con su titulo, director, año de estreno y una breve sinopsis"
      }
    ],
    temperature=1,
    max_completion_tokens=8192,
    top_p=1,
    reasoning_effort="medium",
    stream=True,
    stop=None
)

for chunk in completion:
    print(chunk.choices[0].delta.content or "", end="")

  


