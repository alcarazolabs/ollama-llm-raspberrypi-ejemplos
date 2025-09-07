import requests
import json

# Set up the base URL for the local Ollama API
url = "http://localhost:11434/api/chat"

headers = {"Content-Type": "application/json"}

# Define the payload (your input prompt)
payload = {
    "model": "qwen3:1.7b",  # Replace with the model name you're using
    "messages": [{"role": "user", "content": "que es python?"}],
    "think": False
}

# Send the HTTP POST request with streaming enabled
response = requests.post(url, json=payload, stream=True)

# Check the response status
if response.status_code == 200:
    full_response_content = "" # Variable para acumular la respuesta completa
    print("Obteniendo respuesta de Ollama...") # Mensaje para indicar que se está esperando

    for line in response.iter_lines(decode_unicode=True):
        if line:  # Ignore empty lines
            try:
                # Parse each line as a JSON object
                json_data = json.loads(line)
                # Extract and accumulate the assistant's message content
                if "message" in json_data and "content" in json_data["message"]:
                    full_response_content += json_data["message"]["content"]
            except json.JSONDecodeError:
                print(f"\nError al parsear línea JSON: {line}")
                # Si ocurre un error, aún podrías querer ver lo que se ha acumulado hasta ahora
                # break # O podrías romper el bucle si un error es crítico

    # Una vez que el bucle ha terminado (la respuesta completa ha llegado), imprímela
    print("\nRespuesta completa:") # Añadimos un salto de línea para separar del mensaje anterior
    print(full_response_content)
else:
    print(f"Error: {response.status_code}")
    print(response.text)