# Build details

## Inputs

- TWRP manifest: `https://github.com/minimal-manifest-twrp/platform_manifest_twrp_aosp.git`, branch `twrp-11` (the official minimal AOSP manifest for Android 10+).
- Device tree: `https://github.com/almondnguyen/twrp_device_samsung_a01core.git`, commit `25076ccc634aafcb1f647d44bf42a52b7a2c35c5`.
- Product: `twrp_a01core-eng`.

The device tree is fetched by the exact commit SHA and the workflow checks out that SHA before building. Its `twrp.dependencies` file is empty. Device-tree prebuilts remain part of the pinned tree.

## Build command

The Actions job installs Ubuntu build tools, synchronizes the TWRP 11 manifest, then runs:

```bash
export ALLOW_MISSING_DEPENDENCIES=true
source build/envsetup.sh
lunch twrp_a01core-eng
mka recoveryimage
```

## Outputs and checks

Expected compiler output: `out/target/product/a01core/recovery.img`. The workflow copies it to `artifacts/recovery.img`, creates `artifacts/recovery.tar`, and writes `artifacts/SHA256SUMS.txt`. `scripts/validate_recovery.py` checks Android boot magic, nonzero kernel and ramdisk sizes, and the 32 MiB recovery partition size limit recorded in the device tree. `scripts/verify_artifacts.py` checks presence and checksums. A tar wrapper is not a Samsung Odin package and has not been tested on-device.

## Runner capacity

The workflow uses the standard Ubuntu 22.04 GitHub-hosted runner: 4 CPUs, 16 GB RAM, and 14 GB SSD according to [GitHub's runner specifications](https://docs.github.com/en/actions/how-tos/write-workflows/choose-where-workflows-run/choose-the-runner-for-a-job). It records live disk and memory figures before syncing. The 14 GB disk is a serious constraint for a full Android source sync and build; a standard runner may run out of space before compilation finishes. Parallelism is limited to two for sync and compilation to stay within the available memory. Larger runners are not configured because they may incur charges.

