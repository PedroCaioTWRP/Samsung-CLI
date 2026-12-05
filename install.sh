#!/data/data/com.termux/files/usr/bin/bash
set -Eeuo pipefail

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RESET='\033[0m'

if [[ ! -d /data/data/com.termux ]]; then
    echo "This installer is intended for Termux."
    echo "On Linux/macOS/Windows, install with: python -m pip install ."
    exit 1
fi

echo -e "${GREEN}Samsung CLI installer${RESET}"
echo "Updating package lists..."
pkg update -y

echo "Installing Python, Git, and Android Platform Tools..."
pkg install -y python git android-tools

echo "Installing Samsung CLI and Python dependencies..."
python -m pip install --upgrade pip
python -m pip install .

echo
echo -e "${GREEN}Installation completed.${RESET}"
echo "Run the application with: samsung"
echo -e "${YELLOW}ADB features require USB debugging and an authorized device.${RESET}"
