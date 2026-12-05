# Contributing

Contributions to Samsung-CLI are welcome.

## Before contributing

- Read the README and the documentation in `docs/`.
- Keep changes focused and explain their purpose.
- Do not add features that bypass device/account protections.
- Do not request or store Samsung account passwords, tokens or other secrets.
- Clearly document whether an operation only reads information or changes a device.

## Suggested workflow

1. Fork the repository.
2. Create a branch for your change.
3. Make the change and test it.
4. Update the relevant documentation.
5. Open a pull request with a clear description.

## Code quality

- Keep compatibility with the Python version declared in `pyproject.toml`.
- Handle missing ADB and disconnected devices gracefully.
- Avoid destructive operations and clearly label any operation that changes device state.
