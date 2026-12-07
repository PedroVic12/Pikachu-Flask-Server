import ollama


def perguntar_qwen_direto(
    prompt: str, sistema: str = "Você é um assistente técnico direto."
) -> str:
    """Envia um prompt para o Qwen 2.5 7B e aguarda a resposta completa."""
    # Envia a mensagem para o servidor local do Ollama na porta 11434
    resposta = ollama.chat(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": sistema},
            {"role": "user", "content": prompt},
        ],
    )
    # Retorna apenas o texto gerado pelo modelo
    return resposta["message"]["content"]


def perguntar_qwen_streaming(prompt: str) -> None:
    """Exibe a resposta do Qwen 2.5 7B em tempo real no terminal."""
    # Ativa o modo stream=True para iterar sobre cada pedaço (chunk) gerado
    fluxo = ollama.chat(
        model="qwen2.5:7b",
        messages=[{"role": "user", "content": prompt}],
        stream=True,
    )

    for pedaco in fluxo:
        # Imprime cada fragmento sem pular linha e força a exibição imediata
        print(pedaco["message"]["content"], end="", flush=True)
    print()


if __name__ == "__main__":
    # Exemplo 1: Resposta única
    print("--- Resposta Direta ---")
    texto = perguntar_qwen_direto("Explique a Lei de Ohm em duas frases.")
    print(texto)

    # Exemplo 2: Resposta em streaming
    print("\n--- Resposta em Streaming ---")
    perguntar_qwen_streaming(
        "Crie uma função simples em Python para calcular potência elétrica."
    )
