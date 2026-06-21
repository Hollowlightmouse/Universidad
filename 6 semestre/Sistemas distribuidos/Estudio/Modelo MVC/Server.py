import socket  # Importa el módulo socket para la comunicación en red

host = '127.0.0.1' # Dirección IP local (localhost)
port = 65432       # Puerto donde el servidor escuchará conexiones

# Crea un socket TCP/IP
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((host, port))  # Asocia el socket a la dirección y puerto especificados
    s.listen()            # Comienza a escuchar conexiones entrantes
    print(f"Servidor escuchando {host}:{port}")  # Mensaje indicando que el servidor está listo
    conn, addr = s.accept()  # Espera y acepta una conexión entrante
    with conn:
        print(f"Conectado por {addr}")  # Muestra la dirección del cliente conectado
        while True:
            data = conn.recv(1024)      # Recibe datos del cliente (hasta 1024 bytes)
            if not data:
                break                   # Si no hay datos, termina el bucle (cliente desconectado)
            print(f"Recibido: {data.decode()}")  # Muestra el mensaje recibido
            respuesta = f"Servidor recibio: {data.decode()}"  # Prepara la respuesta al cliente
            conn.sendall(respuesta.encode())  # Envía la respuesta