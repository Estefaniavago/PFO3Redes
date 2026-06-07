import socket
from concurrent.futures import ThreadPoolExecutor

HOST = 'localhost'
PORT = 5000

def procesar_tarea(datos):
    return datos.upper()

def manejar_cliente(conn, addr):
    print(f"Cliente conectado: {addr}")

    datos = conn.recv(1024).decode()

    resultado = procesar_tarea(datos)

    conn.send(resultado.encode())

    conn.close()

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PORT))
    servidor.listen()

    print(f"Servidor escuchando en {HOST}:{PORT}")

    pool = ThreadPoolExecutor(max_workers=5)

    while True:
        conn, addr = servidor.accept()
        pool.submit(manejar_cliente, conn, addr)

if __name__ == "__main__":
    iniciar_servidor()