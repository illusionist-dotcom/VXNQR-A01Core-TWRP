# Safety

- This workflow only compiles and packages files in GitHub Actions.
- It never connects to a phone or writes a device partition.
- Do not flash or boot this image on SM-M013F based on compilation success, the device-tree README, or structural checks alone.
- Confirm exact firmware and bootloader compatibility, image format, partition sizes, AVB behavior, and a tested restoration path before any device-level work.
- `recovery.tar` is simply a tar archive containing `recovery.img`; it is not asserted to be Odin-compatible.
- Preserve the original TWRP tree and stock firmware. No source replacement is required for this build.

