from mkimg import Profile, plain, update

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-CPI4-{version}",
    disk=plain(),
    boot=update(
        """
## /etc/default/u-boot - configuration file

U_BOOT_IS_SETUP='true'

#U_BOOT_ALTERNATIVES="default recovery"
#U_BOOT_DEFAULT="l0"
#U_BOOT_PROMPT="1"
#U_BOOT_ENTRIES="all"
#U_BOOT_MENU_LABEL="Beryllium"
U_BOOT_PARAMETERS="console=ttyS0,115200n81 rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
U_BOOT_FDT="rk3588s-cp4.dtb"

# Device tree overlays
#U_BOOT_FDT_OVERLAYS=""

#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="true"
"""
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    permissions="desktop",
)
