import pandas as pd
import requests
import json
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

open_ai_key= os.getenv("OPENAI_API_KEY")

# =========================================
# EXTRACT
# ==========================c===============

animes = pd.read_csv("titulos.txt", sep="\t")
print(animes.head())
lista_titulos = animes["titulo"].dropna().tolist()

client = OpenAI(api_key=open_ai_key)

def generate_recommendation(titulo):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "Você é um especialista geral em animes."},
            {"role": "user", "content": f"Crie uma recomendação curta personalizada com dois animes (título), baseado em {titulo}. Não utilize aspas duplas na sua mensagem."}
        ]
    )
    return response.choices[0].message.content.strip()

Recomendacoes = []

for titulo in lista_titulos:
    mensagem = generate_recommendation(titulo)
    Recomendacoes.append(mensagem)

print("Recomendações geradas")

## LOAD

df = pd.DataFrame({
    "titulo": lista_titulos,
    "recomendacao": Recomendacoes
})

# Salva como CSV
df.to_csv("recomendacoes.csv", index=False, encoding="utf-8")

print("CSV 'recomendacoes.csv' criado com sucesso!")