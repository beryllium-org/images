from mkimg import Profile, edk2, extlinux, grub

cmdline = "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"

_extlinux_text = """label Beryllium OS ARM
    kernel /vmlinuz-linux-rockchip-rkr3
    initrd /initramfs-linux-rockchip-rkr3.img
    fdt /dtbs/rockchip/rk3588-blueberry-minipc-linux.dtb
"""

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-r58s-{version}",
    disk=edk2("r58-mini"),
    boot=(
        extlinux(_extlinux_text, cmdline),
        grub(
            "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
            dtb="dtbs/rockchip/rk3588-blueberry-minipc-linux.dtb",
        ),
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="desktop",
    metadata=None,
)
