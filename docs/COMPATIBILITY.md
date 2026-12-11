# Compatibility status

The source tree identifies the device family as Samsung Galaxy A01 Core and its README lists SM-M013F among supported models. That is a source-maintainer claim, not proof that this build works with the target phone.

The inspected target identity is SM-M013F with firmware `M013FDDU7AWA1` (CSC INS). The device tree describes prebuilt kernel, ramdisk, DTB, and DTBO bases associated with A013G firmware revisions, including A013GXXU4AVF4 and A013GXXU4AVC6. Compatibility with the target's bootloader, partition layout, AVB state, recovery image format, and firmware revision remains unresolved. A successful compile or image header check does not resolve those questions.

No compatibility claim should be made until the image is independently reviewed against exact target firmware and verified by a safe recovery boot procedure with an explicit recovery plan.

