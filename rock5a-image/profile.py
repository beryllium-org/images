from mkimg import Profile, edk2, extlinux, grub

cmdline = "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
grubcmdl = "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles"
grubdtb = "dtbs/rockchip/rk3588s-rock-5a.dtb"
extlinux_text = """label Beryllium OS ARM
    kernel /vmlinuz-linux-rockchip-rkr3
    initrd /initramfs-linux-rockchip-rkr3.img
    fdt /dtbs/rockchip/rk3588s-rock-5a.dtb
"""

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-Rock5A-{version}",
    disk=edk2(
        "rock-5a",
        seed="/usr/share/edk2/devel/rock-5a/rock-5a_UEFI_Release_latest.img",
    ),
    boot=(extlinux(extlinux_text, cmdline), grub(grubcmdl, dtb=grubdtb)),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="desktop",
)
