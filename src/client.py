#!/usr/bin/env python3
import socket
import sys

def pedir_datos_interactivo():
    while True:
        try:
            a = float(input("Primer número: ").replace(",", "."))
            break
        except ValueError:
            print("Por favor escribe un número válido.")
    while True:
        op = input("Operación (+, -, *, /): ").strip()
        if op in {"+", "-", "*", "/"}:
            break
        print("Operador inválido. Intenta de nuevo.")
    while True:
        try:
            b = float(input("Segundo número: ").replace(",", "."))
            break
        except ValueError:
            print("Por favor escribe un número válido.")
    return a, op, b

def main():
    if len(sys.argv) < 3:
        print("Uso: python3 client.py <IP_SERVIDOR> <PUERTO> [a op b]")
        print("Ejemplos:")
        print("  python3 client.py 192.168.1.10 5000")
        print("  python3 client.py 192.168.1.10 5000 2 + 3")
        # Modo interactivo si no se pasan a/op/b
        ip = input("IP del servidor: ").strip()
        puerto = int(input("Puerto del servidor (ej. 5000): ").strip())
        a, op, b = pedir_datos_interactivo()
    else:
        ip = sys.argv[1]
        puerto = int(sys.argv[2])
        if len(sys.argv) >= 6:
            # Permite: client.py IP PUERTO a op b
            a = float(sys.argv[3].replace(",", "."))
            op = sys.argv[4]
            b = float(sys.argv[5].replace(",", "."))
        else:
            a, op, b = pedir_datos_interactivo()

    mensaje = f"{a} {op} {b}\n".encode("utf-8")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((ip, puerto))
        s.sendall(mensaje)
        data = s.recv(1024).decode("utf-8", errors="ignore").strip()

    if data.startswith("OK "):
        print("Resultado:", data[3:])
    elif data.startswith("ERR "):
        print("Error del servidor:", data[4:])
    else:
        print("Respuesta desconocida:", data)

if __name__ == "__main__":
    main()
