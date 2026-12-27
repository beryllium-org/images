from mkimg import Profile, extlinux, rock4

cmdline = "console=ttyAML0,115200n8 console=ttyS2,1500000n8 console=ttyFIQ0,1500000n8 console=tty1 consoleblank=0 loglevel=3 panic=10 rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs cgroup_enable=cpuset cgroup_memory=1 cgroup_enable=memory swapaccount=1 irqchip.gicv3_pseudo_nmi=0 switolb=1 coherent_pool=2M quiet splash plymouth.ignore-serial-consoles"
boot_text = """label Beryllium OS ARM
    kernel /vmlinuz-linux
    initrd /initramfs-linux.img
    devicetreedir /dtbs/

"""

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-rock4c-plus-Headless-{version}",
    disk=rock4(),
    boot=extlinux(boot_text, cmdline),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat32",
    boot_mount="/boot",
    permissions="headless",
    replacements=(
        ("nvram.txt", "usr/lib/firmware/brcm/brcmfmac43455-sdio.txt"),
    ),
)
