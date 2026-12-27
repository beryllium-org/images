from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-OPI5-ULTRA-Headless-{version}",
    disk=edk2("orangepi-5-ultra"),
    boot=grub(
        "console=ttyFIQ0,1500000n8 console=tty1 console=both rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/rockchip/rk3588-orangepi-5-ultra.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="headless",
    metadata=None,
)
