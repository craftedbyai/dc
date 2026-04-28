#  GROUPSERVER:
import socket
import threading

clients = []  # list of (conn, name) tuples
lock = threading.Lock()


def broadcast(message, sender_name):
    """Send message to all connected clients."""
    with lock:
        for conn, name in clients:
            try:
                conn.send(f"MESSAGE {sender_name}: {message}".encode())
            except:
                pass


def handle_client(conn, addr):
    """Handle an individual client connection."""
    try:
        conn.send("SUBMITNAME".encode())
        name = conn.recv(1024).decode().strip()
        print(f"{name} joined")

        with lock:
            clients.append((conn, name))

        while True:
            data = conn.recv(1024)
            if not data:
                break

            message = data.decode().strip()
            broadcast(message, name)

    except Exception as e:
        print(f"Error: {e}")

    finally:
        with lock:
            clients[:] = [(c, n) for c, n in clients if c != conn]

        conn.close()


def main():
    PORT = 8080

    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("localhost", PORT))
    server.listen(10)

    print(f"The server is running at port {PORT}.")

    try:
        while True:
            conn, addr = server.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.daemon = True
            thread.start()

    except KeyboardInterrupt:
        print("\nServer shutting down.")

    finally:
        server.close()


if __name__ == "__main__":
    main()

# MASTER:
import socket
import threading


def receive_messages(sock):
    """Continuously receive and print messages from server."""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break

            message = data.decode().strip()

            if message.startswith("MESSAGE"):
                print(message[8:])  # strip "MESSAGE " prefix

        except:
            break


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(("localhost", 8080))

    # Get name from server prompt
    prompt = sock.recv(1024).decode().strip()
    if prompt == "SUBMITNAME":
        name = input("Enter your name: ").strip()
        sock.send(name.encode())
        print(f"\n*** Connected as '{name}' ***\n")

    # Start background thread to receive messages
    recv_thread = threading.Thread(target=receive_messages, args=(sock,))
    recv_thread.daemon = True
    recv_thread.start()

    # Master can send messages
    if name.startswith("master"):
        while True:
            try:
                msg = input("Enter a message: ")
                sock.send(msg.encode())
            except (KeyboardInterrupt, EOFError):
                break
    else:
        print("You are a slave - you can only receive messages.")

    recv_thread.join()
    sock.close()


if __name__ == "__main__":
    main()

# SLAVE:
import socket
import threading


def receive_messages(sock):
    """Continuously receive and print messages from server."""
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break

            message = data.decode().strip()

            if message.startswith("MESSAGE"):
                print(message[8:])  # strip "MESSAGE " prefix

        except:
            break


def main():
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(("localhost", 8080))

    prompt = sock.recv(1024).decode().strip()
    if prompt == "SUBMITNAME":
        name = input("Enter your name: ").strip()
        sock.send(name.encode())
        print(f"\n*** Connected as '{name}' - waiting for messages... ***\n")

    # Slave only receives
    recv_thread = threading.Thread(target=receive_messages, args=(sock,))
    recv_thread.daemon = True
    recv_thread.start()

    try:
        recv_thread.join()
    except KeyboardInterrupt:
        pass

    sock.close()


if __name__ == "__main__":
    main()
