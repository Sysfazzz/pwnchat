import socket
import threading

# Define ANSI color codes as constants
class Colors:
    RESET = '\033[0m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    MAGENTA = '\033[35m'

# --- Configuration ---
HOST = '0.0.0.0'
PORT = 5555

# --- State Management ---
clients = [] # Simplified list of client dictionaries

# --- Functions ---

def broadcast(message, current_client=None):
    """Sends a message to all connected clients, except the sender if specified."""
    for client in clients:
        if client != current_client:
            try:
                client['socket'].send(message)
            except:
                remove_client(client)

def remove_client(client):
    """Removes a client from the list when they disconnect."""
    if client in clients:
        clients.remove(client)
        # Format the 'left' message with a magenta username and green text
        broadcast(f"{Colors.GREEN}{Colors.MAGENTA}{client['nickname']}{Colors.GREEN} has left the chat.{Colors.RESET}".encode('utf-8'))
        print(f"[INFO] {client['nickname']} has disconnected.")

def handle_client(client):
    """Handles communication for a single client in a dedicated thread."""
    try:
        nickname = client['socket'].recv(1024).decode('utf-8')
        client['nickname'] = nickname
        print(f"[INFO] New connection: {nickname} connected from {client['socket'].getpeername()}")
        # Format the 'joined' message with a magenta username and green text
        broadcast(f"{Colors.GREEN}{Colors.MAGENTA}{nickname}{Colors.GREEN} has joined the chat!{Colors.RESET}".encode('utf-8'), client)
    except:
        print("[ERROR] Failed to get nickname. Closing connection.")
        remove_client(client)
        return

    while True:
        try:
            message = client['socket'].recv(1024)
            if not message:
                remove_client(client)
                break
            
            # Format the chat message with a magenta nickname and yellow text
            broadcast_message = f"{Colors.MAGENTA}[{client['nickname']}]{Colors.RESET} {Colors.YELLOW}{message.decode('utf-8')}{Colors.RESET}".encode('utf-8')
            broadcast(broadcast_message, client)
        except:
            remove_client(client)
            break

def start_server():
    """Starts the chat server."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[INFO] Server is listening on {HOST}:{PORT}")

    while True:
        client_socket, address = server.accept()
        client_data = {'socket': client_socket, 'nickname': ''}
        clients.append(client_data)
        
        thread = threading.Thread(target=handle_client, args=(client_data,))
        thread.start()

if __name__ == "__main__":
    start_server()