#!/usr/bin/python3
import socket
import threading
import sys

# Define ANSI color codes as constants
class Colors:
    RESET = '\033[0m'
    RED = '\033[31m'
    GREEN = '\033[32m'

# --- Configuration ---
SERVER_IP = "SERVER_IP_HERE"
PORT = 5555

def receive_messages(client_socket):
    """Constantly listens for messages from the server and prints them."""
    while True:
        try:
            message = client_socket.recv(1024).decode('utf-8')
            if message:
                sys.stdout.write('\r\033[K')
                print(message)
                sys.stdout.write(f'{Colors.GREEN}> {Colors.RESET}')
                sys.stdout.flush()
            else:
                print(f"\n{Colors.GREEN}[INFO] Disconnected from server.{Colors.RESET}")
                break
        except:
            break
    client_socket.close()

def send_messages(client_socket, nickname):
    """Waits for user input and sends it to the server."""
    client_socket.send(nickname.encode('utf-8'))
    sys.stdout.write(f'{Colors.GREEN}> {Colors.RESET}')
    sys.stdout.flush()

    while True:
        try:
            message = sys.stdin.readline().strip()
            if message.lower() == 'exit':
                break
            client_socket.send(message.encode('utf-8'))
            sys.stdout.write(f'{Colors.GREEN}> {Colors.RESET}')
            sys.stdout.flush()
        except EOFError:
            break
        except:
            print(f"\n{Colors.RED}[ERROR] Could not send message.{Colors.RESET}")
            break
    client_socket.close()

if __name__ == "__main__":
    NICKNAME = input("Enter your nickname: ")

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((SERVER_IP, PORT))
    except Exception as e:
        print(f"{Colors.RED}[ERROR] Could not connect to server at {SERVER_IP}:{PORT}. Error: {e}{Colors.RESET}")
        sys.exit()

    # Format the intro message with green and red
    connect_msg = f"{Colors.GREEN}Connected! Type {Colors.RED}'exit'{Colors.GREEN} or press {Colors.RED}'Ctrl+C'{Colors.GREEN} to quit.{Colors.RESET}"
    print(connect_msg)

    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.daemon = True
    receive_thread.start()

    send_thread = threading.Thread(target=send_messages, args=(client, NICKNAME))
    send_thread.daemon = True
    send_thread.start()

    try:
        send_thread.join()
    except KeyboardInterrupt:
        # Format the exit message with green and red
        exit_msg = f"\n{Colors.GREEN}[INFO] You pressed {Colors.RED}'Ctrl+C'{Colors.GREEN}. Exiting.{Colors.RESET}"
        print(exit_msg)
    
    client.close()
    sys.exit()