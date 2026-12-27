from mkimg import Profile, edk2, grub

profile = Profile(
    arch="aarch64",
    edition="Gnome",
    name="Beryllium-ARM-Orion-o6-{version}",
    disk=edk2("orion-o6", seed="blank_bios.img"),
    boot=grub(
        "loglevel=3 panic=10 module_blacklist=nvidia,nvidia_modeset,nvidia_uvm,nvidia_drm,pcspkr nouveau.modeset=1 i915.modeset=1 radeon.modeset=1 nvme_load=yes clk_ignore_unused pd_ignore_unused arm64.nopauth console=ttyAMA2,115200 efi=noruntime earlycon=pl011,0x040d0000 arm-smmu-v3.disable_bypass=0 acpi=off console=tty1 console=both rw init=/sbin/init quiet splash plymouth.ignore-serial-consoles",
        dtb="dtbs/cix/sky1-orion-o6-40pin.dtb",
    ),
    version_format="%Y-%m-%d",
    fs="btrfs",
    boot_fs="fat12",
    boot_mount="/boot/efi",
    permissions="desktop",
    metadata=None,
)
