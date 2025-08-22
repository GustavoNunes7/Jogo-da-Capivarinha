#SERVIDOR
import asyncio
import websockets
import random

# Função para lidar com o cliente
async def responder(websocket):
    print("Cliente conectado.")
   
    async for mensagem in websocket:  # Mantém a conexão ativa
        print("Mensagem recebida do cliente:", mensagem)
        numero_secreto = random.randint(1, 101)



        numero_secreto_str = mensagem.split(",") # Divide a string onde houver vírgua e atribui o primeiro número para num1_str e o segundo número para num2_str
        numero = int(numero_secreto_str.strip()) # Remove caracteres especiais e em branco, em seguida, converte para inteiro
        resultado = numero
        resposta = f"Resultado  =é {resultado}"
           
        await websocket.send(resposta)
        print("Resposta enviada ao cliente.")
   

# Função principal para rodar o servidor
async def main():
    async with websockets.serve(responder, "0.0.0.0", 8765):
        print("Servidor WebSocket está funcionando...")
        await asyncio.Future()  # Mantém o servidor rodando

# Executa o servidor
asyncio.run(main())


