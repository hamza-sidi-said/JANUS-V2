import socket


def dns_lookup(hostname):
    try:
        ip = socket.gethostbyname(hostname)
        return ip

    except socket.gaierror:
        return f"Error: Could not resolve hostname '{hostname}'."