from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-Rock5B-Plus-Headless-{version}",
    disk=edk2(
        "rock-5bplus",
        seed="/usr/share/edk2/devel/rock-5bplus/rock-5bplus_UEFI_Release_latest.img",
    ),
    boot=grub(
        "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/rockchip/rk3588-rock-5b-plus.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="headless",
)
