#!/usr/bin/env python3
import socket
import threading

HOST = "0.0.0.0"   # Escucha en todas las interfaces
PORT = 5000        # Puerto TCP configurable (coincidir con el cliente)

ALLOWED = {"+", "-", "*", "/"}

def calcular(a: float, op: str, b: float) -> float:
    if op not in ALLOWED:
        raise ValueError(f"Operador no permitido: {op}")
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("División entre cero")
        return a / b
    # No debería llegar aquí
    raise ValueError("Operador inválido")

def manejar_cliente(conn: socket.socket, addr):
    try:
        data = conn.recv(1024)
        if not data:
            return
        # Protocolo textual simple: "a op b\n" (ej: "2.5 * 4\n")
        linea = data.decode("utf-8", errors="ignore").strip()
        try:
            # Partir respetando espacios: a, op, b
            partes = linea.split()
            if len(partes) != 3:
                raise ValueError("Formato inválido. Use: '<a> <op> <b>' (ej: '2 + 3')")
            a_str, op, b_str = partes
            a = float(a_str.replace(",", "."))
            b = float(b_str.replace(",", "."))
            resultado = calcular(a, op, b)
            mensaje = f"OK {resultado}\n"
        except Exception as e:
            mensaje = f"ERR {str(e)}\n"
        conn.sendall(mensaje.encode("utf-8"))
    finally:
        conn.close()

def main():
    print(f"Servidor escuchando en {HOST}:{PORT} ...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        # Habilitar reuso rápido del puerto
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        while True:
            conn, addr = s.accept()
            print(f"Conexión de {addr}")
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr), daemon=True)
            hilo.start()

if __name__ == "__main__":
    main()
