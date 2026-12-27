from mkimg import Profile, rockchip, update

profile = Profile(
    arch="aarch64",
    edition="Headless",
    name="Beryllium-ARM-Rock5C-Headless-{version}",
    disk=rockchip(),
    boot=update(
        """
## /etc/default/u-boot - configuration file

U_BOOT_IS_SETUP='true'

#U_BOOT_ALTERNATIVES="default recovery"
#U_BOOT_DEFAULT="l0"
#U_BOOT_PROMPT="1"
#U_BOOT_ENTRIES="all"
#U_BOOT_MENU_LABEL="Beryllium"
U_BOOT_PARAMETERS="console=ttyFIQ0,1500000n8 console=tty1 rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
U_BOOT_FDT="rk3588s-rock-5c.dtb"

# Device tree overlays
#U_BOOT_FDT_OVERLAYS=""

#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="true"
"""
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    permissions="headless",
)
