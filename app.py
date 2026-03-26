import requests

url = "http://localhost:11434/api/generate"

system_prompt = """
Você é um agente financeiro inteligente.
Responda apenas perguntas sobre finanças.
Se a pergunta for fora do tema, diga que não pode responder.
Nunca invente informações.
"""

while True:
    pergunta = input("Você: ")

    if pergunta == "sair":
        break

    prompt = system_prompt + "\nUsuário: " + pergunta

    data = {
        "model": "llama3",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=data)

    resposta = response.json()["response"]

    print("Agente:", resposta)