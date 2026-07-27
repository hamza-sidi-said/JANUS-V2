JANUS v2
JANUS v2 is a practical Python-based toolkit designed for cybersecurity and networking learners.

It contains implementations of DNS lookup, port scanning, and banner grabbing, as well as TCP client-server communication and a basic chat system.

The project was built using a modular architecture and includes error handling. It also uses Python's `argparse` and `socket` modules to handle command-line arguments and network communication.

JANUS v2 is not intended to be a professional penetration testing framework. Instead, it is an educational project designed to help learners understand and practice networking and cybersecurity concepts through practical implementations.
## Features

* **DNS Lookup:** Resolves a hostname to its corresponding IP address.
* **Port Scanner:** Scans a specified range of TCP ports to identify open ports.
* **Banner Grabbing:** Connects to a TCP service and retrieves its response or banner information.
* **TCP Client and Server:** Enables sending and receiving data through TCP connections.
* **Chat Client and Server:** Provides basic two-way communication between a client and a server.
* **Error Handling:** Handles common network and connection errors.
## Project Structure

```text
JUNUS v2/
├── main.py
├── README.md
└── janus/
    ├── __init__.py
    ├── dns.py
    ├── banner.py
    ├── scanner.py
    ├── TCP_client.py
    ├── TCP_server.py
    ├── chat_client.py
    └── chat_server.py
```

### File Description

* **`main.py`** — The main entry point of the project. It handles command-line arguments using `argparse` and calls the appropriate functions.
* **`janus/dns.py`** — Provides DNS lookup functionality for resolving hostnames to IP addresses.
* **`janus/scanner.py`** — Implements TCP port scanning over a specified port range.
* **`janus/banner.py`** — Connects to TCP services and retrieves their responses or banner information.
* **`janus/TCP_client.py`** — Implements a TCP client that connects to a server, sends data, and receives a response.
* **`janus/TCP_server.py`** — Implements a TCP server that listens for incoming TCP connections and handles client communication.
* **`janus/chat_client.py`** — Implements an interactive TCP chat client for two-way communication.
* **`janus/chat_server.py`** — Implements an interactive TCP chat server for two-way communication.
* **`janus/__init__.py`** — Initializes the `janus` directory as a Python package.
## Requirements

* Python 3.x
* Windows or Linux
* No external Python packages are required.
* Python standard library modules such as `socket` and `argparse`.
## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd JUNUS-v2
```

### 3. Verify the Python installation

```bash
python --version
```

### 4. Run the tool

```bash
python main.py --help
```

This command displays the available commands and their usage.
## Usage

JUNUS v2 is operated through the command line using the following syntax:

```bash
python main.py <command> [arguments]
```

The available commands are:

```text
dns
banner
scan
server
client
chat_server
chat_client
```

Each command provides a specific networking or cybersecurity-related functionality. The following sections provide the syntax and examples for each command.
## Commands & Examples

### 1. DNS Lookup

Resolves a hostname to its corresponding IP address.

**Syntax:**

```bash
python main.py dns <hostname>
```

**Example:**

```bash
python main.py dns google.com
```

**Example output:**

```text
142.250.x.x
```

---

### 2. Banner Grabbing

Connects to a TCP service and retrieves its response or banner information.

**Syntax:**

```bash
python main.py banner <hostname> <port>
```

**Example:**

```bash
python main.py banner 127.0.0.1 8000
```

**Example output:**

```text
HTTP/1.0 200 OK
Server: SimpleHTTP/0.6 Python/3.14.2
Content-type: text/html; charset=utf-8
```

---

### 3. Port Scanner

Scans a specified range of TCP ports and identifies open and closed ports.

**Syntax:**

```bash
python main.py scan <hostname> <start_port> <end_port>
```

**Example:**

```bash
python main.py scan 127.0.0.1 1 100
```

**Example output:**

```text
The 22 is closed
The 80 is open
The 443 is closed
```

---

### 4. TCP Server

Starts a TCP server that listens for incoming client connections.

**Syntax:**

```bash
python main.py server <host> <port>
```

**Example:**

```bash
python main.py server 127.0.0.1 5000
```

**Example output:**

```text
TCP server listening on 127.0.0.1:5000
Connection received from (...)
Client: HEY SERVER
```

---

### 5. TCP Client

Connects to a TCP server, sends a message, and receives a response.

**Syntax:**

```bash
python main.py client <host> <port>
```

**Example:**

```bash
python main.py client 127.0.0.1 5000
```

**Example output:**

```text
Hello Client!
```

---

### 6. Chat Server

Starts a TCP-based chat server that allows two-way communication with a client.

**Syntax:**

```bash
python main.py chat_server <host> <port>
```

**Example:**

```bash
python main.py chat_server 127.0.0.1 5000
```

**Example output:**

```text
Chat server listening on 127.0.0.1:5000
Client connected from (...)
Client: Hello
Server: Hello Client
```

---

### 7. Chat Client

Connects to a chat server and enables interactive two-way communication.

**Syntax:**

```bash
python main.py chat_client <host> <port>
```

**Example:**

```bash
python main.py chat_client 127.0.0.1 5000
```

**Example session:**

```text
Connected to 127.0.0.1:5000
Type 'exit' to end the chat.

Client: Hello
Server: Hello Client
Client: How are you?
Server: I'm fine.
```

To terminate the chat, type:

```text
exit
```
## Error Handling

JUNUS v2 includes basic error handling to make network operations more reliable and provide clear messages when a connection or network operation fails.

The project handles common errors such as:

* **Hostname resolution errors:** Occur when a hostname cannot be resolved to an IP address.
* **Connection refused:** Occurs when the target host is reachable but no service is accepting connections on the specified port.
* **Connection timeout:** Occurs when a connection or network operation takes longer than the configured timeout.
* **Connection reset:** Occurs when the remote host unexpectedly closes or resets the connection.
* **Operating system errors:** Handles other socket-related errors that may occur during network operations.

These errors are caught and displayed with clear messages instead of allowing the program to terminate with an unhandled exception.
## Learning Objectives

This project was developed as a practical learning experience to strengthen my understanding of networking and cybersecurity concepts through implementation.

By building JUNUS v2, I practiced:

* Python socket programming and TCP communication.
* DNS resolution and hostname handling.
* TCP port scanning.
* Banner grabbing and service responses.
* Client-server communication.
* Command-line interfaces using `argparse`.
* Modular Python project organization.
* Network error handling and exception management.
* Testing and troubleshooting network applications.
## Future Improvements

The following features may be considered for future versions of JUNUS:

* HTTP enumeration and basic web service analysis.
* Improved service and banner detection.
* More advanced port scanning capabilities.
* Logging and result reporting.
* Configuration file support.
* Additional network reconnaissance modules.
* Improved command-line interface and output formatting.
* Expanded error handling and testing.

