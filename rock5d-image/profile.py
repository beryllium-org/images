from mkimg import Profile, extlinux, rockchip

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-Rock5D-{version}",
    disk=rockchip(),
    boot=extlinux(
        """label Beryllium ARM
    kernel /vmlinuz-linux-rockchip-rkr3
    initrd /initramfs-linux-rockchip-rkr3.img
    fdt /dtbs/rockchip/rk3588s-rock-5d.dtb
""",
        "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    permissions="desktop",
)
