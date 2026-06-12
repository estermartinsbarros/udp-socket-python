from socket import *

serverPort = 12000
serverSocket = socket(AF_INET, SOCK_DGRAM)
serverSocket.bind(('', serverPort))

print("O servidor está pronto para receber")

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    print(f"Mensagem recebida: {message.decode()}")
    modifiedMessage = message.decode().encode()
    serverSocket.sendto(modifiedMessage, clientAddress)

#EXECUTAR
#python SERVIDOR.py