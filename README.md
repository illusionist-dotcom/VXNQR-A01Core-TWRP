# VXNQR A01 Core TWRP 11 cloud build

This repository builds a TWRP 11 recovery image using the A01 Core device tree at the pinned revision documented in [BUILD.md](docs/BUILD.md). It does not claim that the resulting image is compatible with the Samsung SM-M013F firmware installed on the target phone.

The workflow can be started from **Actions â†’ Build TWRP 11 for Samsung A01 Core â†’ Run workflow**. A push to `main` that changes build files also starts a build. Artifacts are retained for 14 days.

GitHub-hosted Actions are free for public repositories. Private repositories consume plan minutes; check the repository visibility and current account allowance before dispatching. The workflow contains no self-hosted runner or paid-service setup.

Build outputs include `recovery.img`, a tar wrapper named `recovery.tar` for inspection, checksums, and the build log. Compilation and structural validation do not authorize flashing. See [SAFETY.md](docs/SAFETY.md).

