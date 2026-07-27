import socket


def tcp_client(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)

    try:
        ip = socket.gethostbyname(host)

        s.connect((ip, port))

        data_encoded = "HEY SERVER".encode()
        s.send(data_encoded)

        received_encoded_data = s.recv(1024)

        if not received_encoded_data:
            print("Server closed the connection.")
            return

        print(received_encoded_data.decode())

    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{host}'.")

    except ConnectionRefusedError:
        print(f"Error: Connection refused by {host}:{port}.")

    except socket.timeout:
        print(f"Error: Connection to {host}:{port} timed out.")

    except OSError as e:
        print(f"Client error: {e}")

    finally:
        s.close()