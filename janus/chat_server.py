import socket


def chat_server(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        s.bind((host, port))
        s.listen(5)

        print(f"Chat server listening on {host}:{port}")

        client_socket, client_address = s.accept()

        print(f"Client connected from {client_address}")

        while True:
            received_data = client_socket.recv(1024)

            if not received_data:
                print("Client disconnected.")
                break

            decoded_message = received_data.decode()

            print(f"Client: {decoded_message}")

            if decoded_message.lower() == "exit":
                print("Client ended the chat.")
                break

            sent_message = input("Server: ")

            if sent_message.lower() == "exit":
                client_socket.send(b"exit")
                break

            client_socket.send(sent_message.encode())

        client_socket.close()

    except ConnectionResetError:
        print("Error: Client connection was reset.")

    except OSError as e:
        print(f"Chat server error: {e}")

    finally:
        s.close()