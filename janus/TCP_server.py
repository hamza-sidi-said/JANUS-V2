import socket


def tcp_server(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        s.bind((host, port))
        s.listen(5)

        print(f"TCP server listening on {host}:{port}")

        client_socket, client_address = s.accept()

        print(f"Connection received from {client_address}")

        received_data = client_socket.recv(1024)

        if not received_data:
            print("Client closed the connection.")
            return

        decoded_message = received_data.decode()
        print(f"Client: {decoded_message}")

        sent_message = "Hello Client!".encode()
        client_socket.send(sent_message)

        client_socket.close()

    except OSError as e:
        print(f"Server error: {e}")

    finally:
        s.close()