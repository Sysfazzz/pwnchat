#!/bin/bash

# This script installs client.py as a system-wide command named 'pwnchat'.
# It must be run from the same directory as client.py.

# Define the name for the new command
COMMAND_NAME="pwnchat"
SOURCE_FILE="client.py"
INSTALL_DIR="/usr/local/bin"

# 1. Check if the script is run with sudo, which is required for installation.
if [ "$EUID" -ne 0 ]; then
  echo "Error: This script must be run with sudo."
  echo "Please run it like this: sudo ./install.sh"
  exit 1
fi

# 2. Check if the client.py file exists in the current directory.
if [ ! -f "$SOURCE_FILE" ]; then
  echo "Error: '$SOURCE_FILE' not found."
  echo "Please make sure you are in the same directory as your Python script."
  exit 1
fi

echo "Installing '$SOURCE_FILE' as the '$COMMAND_NAME' command..."

# 3. Make the Python script executable.
echo "-> Making the script executable..."
chmod +x "$SOURCE_FILE"

# 4. Move the script to the installation directory and rename it.
echo "-> Moving script to $INSTALL_DIR/$COMMAND_NAME..."
cp "$SOURCE_FILE" "$INSTALL_DIR/$COMMAND_NAME"

# 5. Final success message.
echo ""
echo "✅ Success!"
echo "You can now run your chat client from anywhere by typing:"
echo "$COMMAND_NAME"