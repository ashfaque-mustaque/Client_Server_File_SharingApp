import socket

def server_program():
    host = '127.0.0.1'  # localhost
    port = 5001         # choose a free port

    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(1)
    print(f"Server listening on {host}:{port}...")

    conn, address = server_socket.accept()
    print(f"Connection from: {address}")

    with open("received_file.txt", "wb") as f:
        while True:
            data = conn.recv(1024)
            if not data:
                break
            f.write(data)

    print("File received successfully.")
    conn.close()

if __name__ == '__main__':
    server_program()
