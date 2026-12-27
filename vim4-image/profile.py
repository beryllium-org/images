from mkimg import Metadata, Profile, extlinux, vim4

CMDLINE = (
    "console=ttyAML0,115200n8 console=tty1 rootwait rw rootflags=subvol=@ "
    "rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
)
# The separate ext4 boot partition is the root of U-Boot's file paths.
BOOT_CONFIG = """default mainline
timeout 5
menu background /beryllium.bmp
label mainline
    menu label Beryllium OS - Khadas VIM4
    kernel /vmlinuz-linux
    initrd /initramfs-linux.img
    fdt /dtbs/amlogic/amlogic-t7-a311d2-khadas-vim4.dtb
"""

profile = Profile(
    arch="aarch64",
    edition="Gnome",
    name="vim4-beryllium-arm-gnome-v{version}",
    disk=vim4(),
    # Reserve space for the mainline kernel, initramfs and full DTB tree.
    slack_kib=524288,
    boot=extlinux(BOOT_CONFIG, CMDLINE, suffix="\n"),
    version_format="%Y%m%d",
    fs="btrfs",
    boot_fs="ext4",
    permissions="desktop",
    metadata=Metadata(
        match="BOARD=VIM4",
        description="Vim 4 Beryllium {edition} edition v{version}",
        duration=160,
    ),
)
