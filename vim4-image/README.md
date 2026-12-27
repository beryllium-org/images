# Khadas VIM4 — mainline Linux, GNOME

This mkimage v2 profile uses the signed Khadas SD loader, an ext4 `/boot`
partition and a Btrfs root. It writes extlinux directly. The DTB is
`/boot/dtbs/amlogic/amlogic-t7-a311d2-khadas-vim4.dtb`; U-Boot sees the
same file as `/dtbs/amlogic/amlogic-t7-a311d2-khadas-vim4.dtb`.

The boot menu uses `/boot/beryllium.bmp`. The Fenix logo lives at
`/usr/share/fenix/logo.bmp`. Both use the Beryllium `be_512x512.png` artwork.

Validate from the images repository with `python ../mkimage/mkimage.py --check -c vim4-image`.
