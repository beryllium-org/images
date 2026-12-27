from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-Nova-Headless-{version}",
    disk=edk2(
        "indiedroid-nova",
        seed="/usr/share/edk2/devel/indiedroid-nova/indiedroid-nova_UEFI_Release_latest.img",
    ),
    boot=grub(
        "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/rockchip/rk3588s-indiedroid-nova.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="headless",
)
