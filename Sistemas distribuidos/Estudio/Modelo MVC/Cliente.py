import socket  # Importa el módulo socket para la comunicación en red

Host = '127.0.0.1'  # Dirección IP del servidor (localhost)
Port = 65432        # Puerto al que se conectará el cliente

# Crea un socket TCP/IP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((Host, Port))  # Se conecta al servidor en la IP y puerto especificados
    while True:
        mensaje = input("Escriba un mensaje (o 'salir' para terminar): ")  # Mensaje que se enviará al servidor
        if mensaje.lower() == 'salir':
            print("Terminando la conexión.")
            break
        s.sendall(mensaje.encode())  # Envía el mensaje codificado al servidor
        data = s.recv(1024)          # Recibe la respuesta del servidor (hasta 1024 bytes)
        print(f"Recibido del servidor: {data.decode()}")  # Muestra la respuesta recibida