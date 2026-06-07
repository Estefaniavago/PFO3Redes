import socket

HOST = 'localhost'
PORT = 5000

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

cliente.connect((HOST, PORT))

mensaje = input("Ingrese una tarea: ")

cliente.send(mensaje.encode())

resultado = cliente.recv(1024).decode()

print("Resultado recibido:", resultado)

cliente.close()