from google import genai

client = genai.Client(api_key="Tu API KEY")

response = client.models.generate_content(
    model="gemini-2.5-flash", 
    contents="¿Cuál es la capital de Francia?"
)

print(response.text)