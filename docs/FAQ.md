# FAQ

## Samsung-CLI does not detect my device

- Check the USB cable and connection.
- Enable USB debugging.
- Approve the authorization prompt on the phone.
- Run `adb devices` and confirm that the device appears as `device`, not `unauthorized`.

## The `samsung` command is not found

From the project directory, run:

```bash
python -m samsung.cli
```

If that works, reinstall the package:

```bash
python -m pip install .
```

## Does Samsung-CLI unlock the bootloader?

No. The bootloader menu displays device properties only.

## Does it flash Samsung firmware?

No. The firmware menu inspects filenames and archive contents; it does not flash firmware.

## Does it bypass Samsung account protection?

No. Samsung-CLI does not bypass account protection or collect passwords.

## Where can I get official Samsung support?

- https://www.samsung.com/br/support/
- https://account.samsung.com/
