# PFO 3 - Rediseño como Sistema Distribuido (Cliente-Servidor)

## Descripción

Este proyecto implementa una arquitectura cliente-servidor utilizando sockets en Python.

El sistema permite que uno o más clientes envíen tareas al servidor mediante una conexión TCP. El servidor recibe las solicitudes y las procesa utilizando un pool de hilos (workers), permitiendo atender múltiples clientes de manera concurrente.

La solución propuesta forma parte de una arquitectura distribuida más amplia que incluye balanceo de carga, mensajería mediante RabbitMQ y almacenamiento distribuido con PostgreSQL y S3.

## Componentes

### Servidor (`server.py`)

El servidor:

- Escucha conexiones entrantes en un puerto TCP.
- Acepta solicitudes de múltiples clientes.
- Utiliza un pool de hilos mediante `ThreadPoolExecutor`.
- Procesa las tareas recibidas.
- Devuelve el resultado al cliente correspondiente.

### Cliente (`client.py`)

El cliente:

- Se conecta al servidor mediante sockets TCP.
- Envía una tarea para ser procesada.
- Espera la respuesta del servidor.
- Muestra el resultado recibido.

## Tecnologías utilizadas

- Python 3
- Socket Programming
- ThreadPoolExecutor
- Arquitectura Cliente-Servidor

## Ejecución

### 1. Iniciar el servidor

```bash
python server.py
```

Salida esperada:

```text
Servidor escuchando en localhost:5000
```

### 2. Ejecutar el cliente

```bash
python client.py
```

### 3. Ingresar una tarea

Ejemplo:

```text
Ingrese una tarea: hola mundo
```

Respuesta:

```text
Resultado recibido: HOLA MUNDO
```

## Arquitectura propuesta

El diseño contempla:

- Clientes web y móviles.
- Balanceador de carga (Nginx/HAProxy).
- Múltiples servidores workers.
- Comunicación asíncrona mediante RabbitMQ.
- Persistencia de datos en PostgreSQL.
- Almacenamiento de archivos en Amazon S3.


## Autor

Estefanía Vago