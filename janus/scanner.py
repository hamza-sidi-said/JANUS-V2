import socket


def scan_ports(hostname, start_port, end_port):
    try:
        ip = socket.gethostbyname(hostname)
        print(f"Scanning {hostname} ({ip})...")

    except socket.gaierror:
        print(f"Error: Could not resolve hostname '{hostname}'.")
        return

    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        try:
            result = s.connect_ex((ip, port))

            if result == 0:
                print(f"The {port} is open")
            else:
                print(f"The {port} is closed")

        except OSError as e:
            print(f"Error scanning port {port}: {e}")

        finally:
            s.close()