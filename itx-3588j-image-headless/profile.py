from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-ITX-3588J-Headless-{version}",
    disk=edk2(
        "itx-3588j",
        seed="/usr/share/edk2/devel/itx-3588j/itx-3588j_UEFI_Release_latest.img",
    ),
    boot=grub(
        "console=ttyS2,115200 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/rockchip/rk3588-firefly-itx-3588j.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="headless",
)
