import argparse

from janus.dns import dns_lookup
from janus.banner import banner_grab
from janus.scanner import scan_ports
from janus.TCP_client import tcp_client
from janus.TCP_server import tcp_server
from janus.chat_server import chat_server
from janus.chat_client import chat_client


parser = argparse.ArgumentParser(
    description="A Python toolkit for learning networking and cybersecurity through practical implementations."
)

subparsers = parser.add_subparsers(
    dest="command",
    required=True,
    help="Available commands"
)


# DNS command
dns_parser = subparsers.add_parser(
    "dns",
    help="DNS lookup"
)

dns_parser.add_argument(
    "hostname",
    help="Target hostname"
)


# Banner command
banner_parser = subparsers.add_parser(
    "banner",
    help="Grab the service banner"
)

banner_parser.add_argument(
    "hostname",
    help="Target hostname"
)

banner_parser.add_argument(
    "port",
    type=int,
    help="Target port"
)


# Port scanner command
scanner_parser = subparsers.add_parser(
    "scan",
    help="Port scanner"
)

scanner_parser.add_argument(
    "hostname",
    help="Target hostname"
)

scanner_parser.add_argument(
    "start_port",
    type=int,
    help="Start port"
)

scanner_parser.add_argument(
    "end_port",
    type=int,
    help="End port"
)


# TCP client command
client_parser = subparsers.add_parser(
    "client",
    help="TCP client"
)

client_parser.add_argument(
    "host",
    help="Target host"
)

client_parser.add_argument(
    "port",
    type=int,
    help="Target port"
)


# TCP server command
server_parser = subparsers.add_parser(
    "server",
    help="TCP server"
)

server_parser.add_argument(
    "host",
    help="Working host"
)

server_parser.add_argument(
    "port",
    type=int,
    help="Working port"
)


# Chat server command
chat_server_parser = subparsers.add_parser(
    "chat_server",
    help="TCP chat server"
)

chat_server_parser.add_argument(
    "host",
    help="Working host"
)

chat_server_parser.add_argument(
    "port",
    type=int,
    help="Working port"
)


# Chat client command
chat_client_parser = subparsers.add_parser(
    "chat_client",
    help="TCP chat client"
)

chat_client_parser.add_argument(
    "host",
    help="Target host"
)

chat_client_parser.add_argument(
    "port",
    type=int,
    help="Target port"
)


args = parser.parse_args()


if args.command == "dns":
    print(dns_lookup(args.hostname))

elif args.command == "banner":
    print(banner_grab(args.hostname, args.port))

elif args.command == "scan":
    scan_ports(
        args.hostname,
        args.start_port,
        args.end_port
    )

elif args.command == "server":
    tcp_server(
        args.host,
        args.port
    )

elif args.command == "client":
    tcp_client(
        args.host,
        args.port
    )

elif args.command == "chat_server":
    chat_server(
        args.host,
        args.port
    )

elif args.command == "chat_client":
    chat_client(
        args.host,
        args.port
    )