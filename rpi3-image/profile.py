from mkimg import Disk, Part, Profile, extlinux, update

CMDLINE = "rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs plymouth.ignore-serial-consoles quiet splash loglevel=3"
BOOT_CONFIG = f"""
## /etc/default/u-boot - configuration file

U_BOOT_IS_SETUP='true'

#U_BOOT_ALTERNATIVES="default recovery"
#U_BOOT_DEFAULT="l0"
#U_BOOT_PROMPT="1"
#U_BOOT_ENTRIES="all"
U_BOOT_MENU_LABEL="Beryllium"
U_BOOT_PARAMETERS="{CMDLINE}"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

U_BOOT_KERNEL_OVERRIDES="kernel8.img"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
#U_BOOT_FDT="bcm2711-rpi-400.dtb"

# Device tree overlays
#U_BOOT_FDT_OVERLAYS=""

#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="false"
"""

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-RPI3-{version}",
    # The Pi 3 boot ROM needs an MBR entry for the FAT partition.
    disk=Disk(
        table="msdos",
        parts=(
            Part("boot", "1MiB", "512M", hint="fat32", flags=("boot",)),
            Part("root", "512M", "100%", hint="root", label="primary"),
        ),
    ),
    boot=(extlinux(BOOT_CONFIG, CMDLINE), update(BOOT_CONFIG)),
    version_format="%Y-%m-%d",
    fs="btrfs",
    permissions="desktop",
)
