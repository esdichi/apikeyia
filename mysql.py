from groq import Groq
import pymysql

# ==============================
# CONFIGURACIÓN
# ==============================

client = Groq(api_key="YU API KEY",)

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "pruebas",
    "cursorclass": pymysql.cursors.DictCursor
}

TABLAS = """
Estructura de las tablas disponibles:

usuarios(
    id INT,
    nombre VARCHAR(100),
    email VARCHAR(100),
    edad INT
)

ventas(
    id INT,
    usuario_id INT,
    producto VARCHAR(100),
    precio DECIMAL(10,2),
    fecha DATE
)
"""

# ==============================
# INPUT DEL USUARIO
# ==============================

consulta_usuario = input("¿Qué consulta SQL quiere?: ")

# ==============================
# PROMPT PARA LA IA
# ==============================

prompt = f"""
Eres un experto en MySQL.
Con las siguientes tablas:

{TABLAS}

El usuario quiere:
"{consulta_usuario}"

Devuelve SOLO la sentencia SQL en MySQL.
NO expliques nada.
NO uses markdown.
"""

# ==============================
# LLAMADA A LA IA
# ==============================

completion = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[{"role": "user", "content": prompt}],
    temperature=0,
    max_completion_tokens=500
)

sql_generado = completion.choices[0].message.content.strip()

print("\n📄 SQL generado por la IA:")
print(sql_generado)

# ==============================
# EJECUTAR SQL CON PYMYSQL
# ==============================

try:
    connection = pymysql.connect(**DB_CONFIG)

    with connection.cursor() as cursor:
        cursor.execute(sql_generado)

        # Si es un SELECT
        if sql_generado.lower().startswith("select"):
            resultado = cursor.fetchall()
            print("\n📊 Resultado:")
            for fila in resultado:
                print(fila)
        else:
            connection.commit()
            print("\n✅ Consulta ejecutada correctamente")

except Exception as e:
    print("\n❌ Error ejecutando la consulta:")
    print(e)

finally:
    if 'connection' in locals():
        connection.close()
