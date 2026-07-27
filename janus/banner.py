import socket

def banner_grab(host, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(5)

    try:
        s.connect((host, port))

        request = (
            f"GET / HTTP/1.1\r\n"
            f"Host: {host}\r\n"
            f"Connection: close\r\n\r\n"
        )

        s.send(request.encode())

        response = s.recv(1024)

        return response.decode(errors="ignore")

    except socket.gaierror:
        return f"Error: Could not resolve hostname '{host}'."

    except ConnectionRefusedError:
        return f"Error: Connection refused by {host}:{port}."

    except socket.timeout:
        return f"Error: Connection to {host}:{port} timed out."

    except OSError as e:
        return f"Network error: {e}"

    finally:
        s.close()