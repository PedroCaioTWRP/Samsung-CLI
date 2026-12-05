# Usage

Launch Samsung-CLI from the terminal:

```bash
samsung
```

Alternatively:

```bash
python -m samsung.cli
```

## Operations menu

The main menu provides these entries:

1. **Unlock Bootloader** — displays device bootloader-related properties. It does not unlock the bootloader.
2. **Flash Samsung Firmware** — identifies firmware filename components and inspects archive contents. It does not flash firmware.
3. **Samsung Assistant** — provides the ADB-based device information functions implemented by the project.
4. **Firmware Content Extractor** — inspects firmware archive contents. Check the current module before assuming extraction is available.
5. **Apply Unlock Permission** — displays information and official Samsung support links. It does not submit an unlock request.

Choose an operation by entering its number. Use `q` to quit or return where the module menu offers that option.

## ADB connection

For ADB-based functions:

1. Enable Developer options and USB debugging on the Android device.
2. Connect the device to the computer, or configure wireless debugging.
3. Approve the debugging authorization prompt on the device.
4. Check that ADB detects the device:

```bash
adb devices
```

Only continue when the device is listed as authorized (`device`).
