import socket


def chat_client(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)

    try:
        ip = socket.gethostbyname(host)

        s.connect((ip, port))

        print(f"Connected to {host}:{port}")
        print("Type 'exit' to end the chat.")

        while True:
            entered_message = input("Client: ")

            if entered_message.lower() == "exit":
                s.send(b"exit")
                break

            s.send(entered_message.encode())

            received_encoded_data = s.recv(1024)

            if not received_encoded_data:
                print("Server disconnected.")
                break

            received_message = received_encoded_data.decode()

            if received_message.lower() == "exit":
                print("Server ended the chat.")
                break

            print(f"Server: {received_message}")

    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{host}'.")

    except ConnectionRefusedError:
        print(f"Error: Connection refused by {host}:{port}.")

    except socket.timeout:
        print(f"Error: Connection to {host}:{port} timed out.")

    except ConnectionResetError:
        print("Error: Server connection was reset.")

    except OSError as e:
        print(f"Chat client error: {e}")

    finally:
        s.close()