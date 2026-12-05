<div align="center">

  <a href="https://github.com/PedroCaioTWRP/Samsung-CLI">
    <img src="https://img.shields.io/badge/Samsung_CLI-1428A0?style=flat&logo=samsung&logoColor=white" alt="Samsung CLI" width="200" />
  </a>

  <br>

  Windows, macOS, Linux, and Termux.

  [![Version](https://img.shields.io/pypi/v/samsung-cli?label=Version&labelColor=black&color=brightgreen)](https://pypi.org/project/samsung-cli/)
  [![Changelog](https://img.shields.io/badge/Changelog-blue?style=flat)](CHANGELOG.md)
  [![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

  ---

</div>

### Requirements

Python >= 3.9

### Install

```bash
pip install samsung-cli
```

### Usage

```bash
samsung
```

### Operations

- Samsung Bootloader Information
- Samsung Firmware Information
- Samsung Device Assistant
- Firmware Content Extractor
- Samsung Account Information

### Notes

On Termux, install Android Platform Tools:

```bash
pkg install android-tools
```

Some USB operations may require additional permissions or supported hardware.

### Quick Installation (for Termux)

```bash
pkg update -y
pkg install python git android-tools -y
git clone https://github.com/PedroCaioTWRP/Samsung-CLI.git
cd Samsung-CLI
bash install.sh
```

### Disclaimer

Samsung CLI is an independent community project and is not affiliated with or endorsed by Samsung Electronics.
