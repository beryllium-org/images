from mkimg import Metadata, Profile, plain, update

profile = Profile(
    arch="aarch64",
    edition="Cinnamon",
    name="edge2-beryllium-arm-cinnamon-v{version}",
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
U_BOOT_PARAMETERS="${bootargs} console=ttyFIQ0,1500000 console=tty0 console=both lcd_panel=${lcd_panel} fan=${fan_mode} rootwait rw init=/sbin/init rootfstype=btrfs rootflags=subvol=@ quiet splash plymouth.ignore-serial-consoles"
#U_BOOT_ROOT=""
#U_BOOT_TIMEOUT="50"

# Device tree file (will be searched and copied to /boot if U_BOOT_COPY_DTB_TO_BOOT=true)
U_BOOT_FDT="rk3588s-khadas-edge2.dtb"

# Device tree overlays
#U_BOOT_FDT_OVERLAYS=""

#U_BOOT_SYNC_DTBS="true"
U_BOOT_COPY_DTB_TO_BOOT="true"
"""
    ),
    version_format="%Y%m%d",
    fs="btrfs",
    simple_vfat=True,
    permissions="desktop",
    metadata=Metadata(
        match="BOARD=Edge2",
        description="Edge2 Beryllium OS {edition} edition v{version}",
        duration=250,
    ),
)
