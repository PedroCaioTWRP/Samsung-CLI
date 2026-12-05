#!/data/data/com.termux/files/usr/bin/bash
set -e

G='\033[0;32m'
N='\033[0m'

TOTAL_STEPS=7
STEP=0

run_step() {
    STEP=$((STEP + 1))
    local msg="$1"
    shift

    printf "[%d/%d] %s... " "$STEP" "$TOTAL_STEPS" "$msg"

    if output=$("$@" 2>&1); then
        echo -e "${G}✔${N}"
    else
        echo "✘"
        echo "$output"
        exit 1
    fi
}

arch=$(dpkg --print-architecture)

if [[ "$arch" != "aarch64" && "$arch" != "arm" ]]; then
    echo "Arquitetura não suportada: $arch"
    exit 1
fi

run_step "Updating packages" pkg update
run_step "Installing Python" pkg install -y python
run_step "Installing Git" pkg install -y git
run_step "Installing ADB" pkg install -y android-tools
run_step "Installing USB utilities" pkg install -y libusb
run_step "Installing Rich" python -m pip install rich
run_step "Installing Samsung CLI" python -m pip install -e .

echo -e "\n${G}✔ Installation completed successfully${N}"
echo "Run command: Samsung CLI"
chmod +x install.sh
./install.sh
