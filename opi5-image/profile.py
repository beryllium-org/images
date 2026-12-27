from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-OPI5-{version}",
    disk=edk2("orangepi-5"),
    boot=grub(
        "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/rockchip/rk3588s-orangepi-5.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="desktop",
    metadata=None,
)
