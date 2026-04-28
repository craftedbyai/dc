# GROUPSERVER:
import socket
import threading

clients, lock = [], threading.Lock()


def broadcast(msg, sender):
    with lock:
        for conn, _ in clients:
            try:
                conn.send(f"MESSAGE {sender}: {msg}".encode())
            except Exception:
                pass


def handle(conn):
    try:
        conn.send(b"SUBMITNAME")
        name = conn.recv(1024).decode().strip()
        print(f"{name} joined")
        with lock:
            clients.append((conn, name))
        while True:
            data = conn.recv(1024)
            if not data:
                break
            broadcast(data.decode().strip(), name)
    except Exception as e:
        print(f"Error: {e}")
    finally:
        with lock:
            clients[:] = [(c, n) for c, n in clients if c != conn]
        conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(("localhost", 8080))
server.listen(10)
print("Server running on port 8080.")
try:
    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle, args=(conn,), daemon=True).start()
except KeyboardInterrupt:
    print("\nShutting down.")
finally:
    server.close()

# MASTER:
import socket
import threading
import sys


def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            msg = data.decode().strip()
            if msg.startswith("MESSAGE"):
                sys.stdout.write(f"\r\033[K{msg[8:]}\n")  # \033[K clears entire line
                sys.stdout.flush()
        except Exception:
            break


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("localhost", 8080))
if sock.recv(1024).decode().strip() == "SUBMITNAME":
    name = input("Enter your name: ").strip()
    sock.send(name.encode())
    print(f"\n*** Connected as '{name}' ***\n")

threading.Thread(target=receive, args=(sock,), daemon=True).start()

while True:
    try:
        msg = input("Enter message: ")
        sock.send(msg.encode())
    except (KeyboardInterrupt, EOFError):
        break

sock.close()

# SLAVE:
import socket
import threading


def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            msg = data.decode().strip()
            if msg.startswith("MESSAGE"):
                print(msg[8:])
        except Exception:
            break


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("localhost", 8080))
if sock.recv(1024).decode().strip() == "SUBMITNAME":
    name = input("Enter your name: ").strip()
    sock.send(name.encode())
    print(f"\n*** Connected as '{name}' - waiting for messages... ***\n")

t = threading.Thread(target=receive, args=(sock,), daemon=True)
t.start()
try:
    t.join()
except KeyboardInterrupt:
    pass
sock.close()
