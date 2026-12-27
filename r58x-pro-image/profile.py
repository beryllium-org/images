from mkimg import Profile, rockchip, update

cmdline = "console=ttyFIQ0,1500000n8 console=tty1 console=both rootwait rw init=/sbin/init rootflags=subvol=@ rootfstype=btrfs quiet splash plymouth.ignore-serial-consoles"
boot_text = f"""
## /etc/default/u-boot - configuration file

U_BOOT_IS_SETUP='true'

#U_BOOT_ALTERNATIVES="default recovery"
#U_BOOT_DEFAULT="l0"
#U_BOOT_PROMPT="1"
#U_BOOT_ENTRIES="all"
#U_BOOT_MENU_LABEL="Beryllium"
U_BOOT_PARAMETERS="{cmdline}"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
U_BOOT_FDT="rk3588-blueberry-edge-v12-maizhuo-linux.dtb"

# Device tree overlays
#U_BOOT_FDT_OVERLAYS=""

#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="true"
"""

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="Beryllium-ARM-r58x-pro-{version}",
    disk=rockchip(end="528M"),
    boot=update(boot_text),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat32",
    boot_mount="/boot",
    permissions="desktop",
)
