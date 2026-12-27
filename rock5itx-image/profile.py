from mkimg import Profile, edk2, extlinux, grub

GRUB_CMDLINE = "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles"
GRUB_DTB = "/dtbs/rockchip/rk3588-rock-5-itx.dtb"

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-Rock5-ITX-{version}",
    disk=edk2(
        "rock-5-itx",
        seed="/usr/share/edk2/devel/rock-5-itx/rock-5-itx_UEFI_Release_latest.img",
    ),
    boot=(
        extlinux(
            """label Beryllium OS ARM
    kernel /vmlinuz-linux-rockchip-rkr3
    initrd /initramfs-linux-rockchip-rkr3.img
    fdt /dtbs/rockchip/rk3588-rock-5-itx.dtb
""",
            "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles",
        ),
        grub(GRUB_CMDLINE, dtb=GRUB_DTB),
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="desktop",
)
