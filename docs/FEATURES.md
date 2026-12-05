# Features

This document describes the intended scope of the five menu entries. Exact options depend on the code currently present in each module.

## 1. Unlock Bootloader

Reads bootloader and device properties through ADB, such as model, Android version, verified boot state and lock-related properties.

**Important:** this is an information/diagnostics screen. It does not unlock the bootloader or change device security settings.

## 2. Flash Samsung Firmware

Inspects firmware package filenames and archive contents. It can help identify common package components such as BL, AP, CP, CSC and HOME_CSC when those names are present.

**Important:** this module does not flash firmware.

## 3. Samsung Assistant

Provides ADB-based device diagnostics. Depending on the current module implementation, this can include device properties, battery information, storage information and installed application package names.

## 4. Firmware Content Extractor

Inspects the contents of supported firmware archives, such as ZIP or TAR files, according to the current implementation.

Do not assume that listing archive contents means the archive is extracted.

## 5. Apply Unlock Permission

Explains Samsung account/support limitations and provides official Samsung links.

**Important:** it does not request unlock permission, collect account credentials or bypass account protections.
