from mkimg import Profile, sunxi, update

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-OPI-ZERO-2W-{version}",
    version_format="%Y-%m-%d",
    fs="btrfs",
    disk=sunxi(),
    boot=update(
        """
## /etc/default/u-boot - configuration file

U_BOOT_IS_SETUP='true'

#U_BOOT_ALTERNATIVES="default recovery"
#U_BOOT_DEFAULT="l0"
#U_BOOT_PROMPT="1"
#U_BOOT_ENTRIES="all"
#U_BOOT_MENU_LABEL="Beryllium"
U_BOOT_PARAMETERS="console=ttyS0,115200 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
U_BOOT_FDT="sun50i-h618-orangepi-zero2w.dtb"

# Device tree overlays
U_BOOT_FDT_OVERLAYS="sun50i-h616-gpu.dtbo"


#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="true"
"""
    ),
    permissions="desktop",
)
