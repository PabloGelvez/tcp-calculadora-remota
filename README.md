# Calculadora Remota TCP (Cliente/Servidor en Python)

Este proyecto implementa una calculadora remota utilizando sockets TCP para reforzar conceptos del protocolo TCP y la comunicación entre procesos en red.
El cliente envía una operación aritmética al servidor, el servidor la procesa y devuelve el resultado.

---

## Datos del curso
- **Autores:** Juan Pablo Gelvez y Edimerk Santos
- **Materia:** Redes
- **Grupo:** A
- **Docente:** Luz Marina Santos

---

## Objetivos del trabajo
- Reforzar el funcionamiento del protocolo de transporte TCP.
- Desarrollar una arquitectura Cliente–Servidor en red local.
- Analizar el intercambio de mensajes usando Wireshark.
- Publicar el código en GitHub como parte del entregable.

---

## Descripción general
Se implementaron dos programas en Python usando sockets TCP:

- **Servidor (Debian VM):** Escucha conexiones en el puerto 5000, recibe `a op b`, procesa y devuelve el resultado.
- **Cliente (Ubuntu VM):** Solicita dos números y una operación, envía al servidor y muestra el resultado retornado.

El mensaje se envía en una sola línea de texto con el formato:
```
<numero1> <operador> <numero2>\n
```
Ejemplo de intercambio capturado:
```
8.0 + 9.0
OK 17.0
```

---

## Ejecución del Servidor (Debian)
```bash
python3 server.py
```
Salida esperada:
```
Servidor escuchando en 0.0.0.0:5000 ...
Conexión de ('192.168.1.29', 47546)
```

---

## Ejecución del Cliente (Ubuntu)
**Modo interactivo**
```bash
python3 client.py 192.168.1.11 5000
```
**Modo por argumentos**
```bash
python3 client.py 192.168.1.11 5000 8 + 9
```
Salida:
```
Resultado: 17.0
```

---

## Captura en Wireshark (Evidencia)
Filtro usado:
```
tcp.port == 5000
```
Se verificó en **Follow TCP Stream** el intercambio:
```
8.0 + 9.0
OK 17.0
```
La captura se incluye en `evidencias/captura_calculadora.pcapng`.


---

## Estructura del repositorio
```
tcp-calculadora-remota/
├── src/
│   ├── server.py
│   └── client.py
├── evidencias/
│   ├── captura_calculadora.pcapng
│   └── captura_stream.png   (opcional)
└── README.md
```

---

## Tecnologías utilizadas
- Python 3 – sockets TCP
- Debian (Servidor) / Ubuntu (Cliente)
- VirtualBox (modo red puente)
- Wireshark (captura de tráfico TCP)

---
