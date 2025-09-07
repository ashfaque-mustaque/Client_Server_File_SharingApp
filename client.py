import socket

def client_program():
    host = '127.0.0.1'  # server IP
    port = 5001

    client_socket = socket.socket()
    client_socket.connect((host, port))

    with open("send_file.txt", "rb") as f:
        data = f.read(1024)
        while data:
            client_socket.send(data)
            data = f.read(1024)

    print("File sent successfully.")
    client_socket.close()

if __name__ == '__main__':
    client_program()
