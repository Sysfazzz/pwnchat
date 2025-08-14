#!/bin/bash

# This script installs server.py as a system-wide background service.
# It must be run from the same directory as server.py.

# --- Configuration ---
SERVICE_NAME="pwnchat_server"
SOURCE_FILE="server.py"
INSTALL_DIR="/usr/local/share/pwnchat_server" # Directory to store the python script
SERVICE_FILE_PATH="/etc/systemd/system/${SERVICE_NAME}.service"
PYTHON_PATH="/usr/bin/python3" # Path to your python3 executable

# 1. Check if the script is run with sudo.
if [ "$EUID" -ne 0 ]; then
  echo "Error: This script must be run with sudo."
  echo "Please run it like this: sudo ./install_server.sh"
  exit 1
fi

# 2. Check if the server.py file exists.
if [ ! -f "$SOURCE_FILE" ]; then
  echo "Error: '$SOURCE_FILE' not found."
  echo "Please make sure you are in the same directory as your Python script."
  exit 1
fi

echo "Installing '$SOURCE_FILE' as the '$SERVICE_NAME' service..."

# 3. Create the installation directory and copy the script.
echo "-> Creating directory $INSTALL_DIR..."
mkdir -p "$INSTALL_DIR"
echo "-> Copying script to $INSTALL_DIR..."
cp "$SOURCE_FILE" "$INSTALL_DIR/"

# 4. Create the systemd service file.
echo "-> Creating systemd service file at $SERVICE_FILE_PATH..."
cat << EOF > "$SERVICE_FILE_PATH"
[Unit]
Description=PwnChat Server
After=network.target tailscale.service

[Service]
User=pi
Group=pi
WorkingDirectory=$INSTALL_DIR
ExecStart=$PYTHON_PATH $INSTALL_DIR/$SOURCE_FILE
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
EOF

# 5. Reload systemd, enable, and start the service.
echo "-> Reloading systemd daemon..."
systemctl daemon-reload

echo "-> Enabling service to start on boot..."
systemctl enable "$SERVICE_NAME"

echo "-> Starting service now..."
systemctl start "$SERVICE_NAME"

# 6. Final success message.
echo ""
echo "✅ Success!"
echo "The '$SERVICE_NAME' is now running in the background."
echo "It will automatically start when the system boots."