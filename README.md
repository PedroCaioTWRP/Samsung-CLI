<div align="center">

  <a href="https://github.com/PedroCaioTWRP/Samsung-CLI">
    <img src="https://img.shields.io/badge/Samsung_CLI-1428A0?style=flat&logo=samsung&logoColor=white" alt="Samsung CLI" width="200" />
  </a>

  <br>

  **Samsung device diagnostics and firmware archive inspection**

  [![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com/PedroCaioTWRP/Samsung-CLI)
  [![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

  Windows · macOS · Linux · Termux

</div>

## Features

1. **Unlock Bootloader** — reads Android bootloader-related properties through ADB. It does not unlock the bootloader.
2. **Flash Samsung Firmware** — inspects common Samsung firmware filename components and archive metadata. It does not flash.
3. **Samsung Assistant** — reads device properties, battery, storage, and third-party package names through ADB.
4. **Firmware Content Extractor** — inventories ZIP/TAR archive contents without extracting or executing files.
5. **Apply Unlock Permission** — explains the limitations of Samsung's consumer bootloader authorization options and links to official support.

## Requirements

- Python 3.9 or newer
- Rich (`rich>=13.0.0`)
- Android Platform Tools (`adb`) for connected-device features

ADB is optional for offline archive inspection.

## Install on Termux

```bash
pkg update -y
pkg install -y python git android-tools
git clone https://github.com/PedroCaioTWRP/Samsung-CLI.git
cd Samsung-CLI
bash install.sh
```

Start with:

```bash
samsung
```

## Install on Linux, macOS, or Windows

From the repository directory:

```bash
python -m pip install .
```

Then run:

```bash
samsung
```

## ADB setup

1. Enable USB debugging on the Android device.
2. Connect the device and approve the computer authorization prompt.
3. Check the connection with `adb devices`.
4. Run Samsung CLI.

The included device diagnostics use read-only ADB commands.

## Safety and limitations

- Samsung CLI does not unlock bootloaders, apply unlock permissions, bypass account protections, or collect Samsung passwords.
- Firmware features inspect filenames and archive metadata. They do not flash, install, patch, or modify firmware.
- Archive inventory does not extract files to disk.
- Bootloader availability depends on the exact device, software build, and regional/carrier policy. This tool cannot change those policies.
- Samsung CLI is an independent community project and is not affiliated with Samsung Electronics.

## License

MIT. See [LICENSE](LICENSE).


## Documentation

Complete project documentation:

| Document | Description |
|---|---|
| [Installation](docs/INSTALLATION.md) | Installation instructions |
| [Usage](docs/USAGE.md) | How to use Samsung-CLI |
| [Features](docs/FEATURES.md) | Module descriptions |
| [FAQ](docs/FAQ.md) | Frequently asked questions |
| [Contributing](docs/CONTRIBUTING.md) | Contribution guidelines |
| [Changelog](docs/CHANGELOG.md) | Version history |


## Documentation

Complete project documentation:

| Document | Description |
|---|---|
| [Installation](docs/INSTALLATION.md) | Installation instructions |
| [Usage](docs/USAGE.md) | How to use Samsung-CLI |
| [Features](docs/FEATURES.md) | Module descriptions |
| [FAQ](docs/FAQ.md) | Frequently asked questions |
| [Contributing](docs/CONTRIBUTING.md) | Contribution guidelines |
| [Changelog](docs/CHANGELOG.md) | Version history |
