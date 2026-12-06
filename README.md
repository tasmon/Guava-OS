<div align="center">

<img src="config/includes.chroot_after_packages/usr/share/guava/logo.svg" width="120" alt="Guava OS logo">

# Guava OS

**A modern, lightweight desktop OS. Small download, runs from a USB stick on almost any 64-bit PC, and fetches everything else once you are online.**

[Download](https://github.com/tasmon/Guava-OS/releases/latest) &nbsp;|&nbsp; [Report a problem](https://github.com/tasmon/Guava-OS/issues) &nbsp;|&nbsp; info@linkcore.xyz

<p>
<a href="https://github.com/tasmon/Guava-OS/releases"><img src="https://img.shields.io/github/v/release/tasmon/Guava-OS?include_prereleases&label=release&color=ff4f7b" alt="Latest release"></a>
<a href="https://github.com/tasmon/Guava-OS/actions/workflows/build.yml"><img src="https://img.shields.io/github/actions/workflow/status/tasmon/Guava-OS/build.yml?label=ISO%20build" alt="ISO build status"></a>
<a href="https://github.com/tasmon/Guava-OS/releases"><img src="https://img.shields.io/github/downloads/tasmon/Guava-OS/total?color=2fbf71" alt="Downloads"></a>
<a href="LICENSE"><img src="https://img.shields.io/github/license/tasmon/Guava-OS?color=blue" alt="MIT licence"></a>
<img src="https://img.shields.io/badge/status-alpha-orange" alt="Alpha">
</p>
<p>
<img src="https://img.shields.io/badge/base-Debian%2013-A81D33?logo=debian&logoColor=white" alt="Debian 13">
<img src="https://img.shields.io/badge/kernel-Linux%206.12%20LTS-FCC624?logo=linux&logoColor=black" alt="Linux 6.12 LTS">
<img src="https://img.shields.io/badge/arch-x86__64-5b6cff" alt="x86_64">
<img src="https://img.shields.io/badge/Secure%20Boot-supported-2fbf71" alt="Secure Boot">
<img src="https://img.shields.io/badge/CPU-Core%202%20Duo%20and%20newer-ff4f7b" alt="Core 2 Duo and newer">
<img src="https://img.shields.io/badge/build%20on-Windows%20%7C%20Linux%20%7C%20GitHub-0078D6?logo=windows&logoColor=white" alt="Build on Windows, Linux or GitHub">
</p>

</div>

> **Status: early alpha (0.2.0-alpha).** Guava OS is a live system: you can try it without touching your hard drive. The disk installer is a *preview*. Please report anything that does not work on your hardware.

---

## Contents

1. [What is Guava OS?](#what-is-guava-os)
2. [Highlights](#highlights)
3. [Download and verify](#download-and-verify)
4. [System requirements](#system-requirements)
5. [Make a bootable USB stick](#make-a-bootable-usb-stick)
6. [Start your computer from the USB stick](#start-your-computer-from-the-usb-stick)
7. [Secure Boot](#secure-boot)
8. [Your first five minutes](#your-first-five-minutes)
9. [Software: what is included and how to get more](#software-what-is-included-and-how-to-get-more)
10. [Wi-Fi, Bluetooth and other hardware](#wi-fi-bluetooth-and-other-hardware)
11. [Installing to your hard drive (preview)](#installing-to-your-hard-drive-preview)
12. [Updating](#updating)
13. [Troubleshooting](#troubleshooting)
14. [FAQ](#faq)
15. [Known limitations](#known-limitations)
16. [Build it yourself](#build-it-yourself) (Windows, Linux or GitHub)
17. [Project layout and customising](#project-layout-and-customising)
18. [Licences and trademarks](#licences-and-trademarks)

---

## What is Guava OS?

Guava OS is a small, fast desktop operating system designed to feel modern. It has a translucent top bar with an *Applications* menu and a centred clock, a floating dock at the bottom, clean windows with minimize, maximize and close buttons, flat icons and a calm colour palette.

Under the hood it is **Debian 13 "trixie"** (64-bit, Linux 6.12 LTS) with a handful of lightweight desktop components. That keeps it fast on old computers while giving newer hardware, including recent Wi-Fi chips, a current kernel.

The ISO is deliberately small. It contains only what is needed to boot, get online and use the web. Everything else is downloaded when you want it.

## Highlights

- **Modern, polished interface**: translucent top bar, floating dock, clean window titlebars, Guava wallpapers, and a branded boot menu and boot screen.
- **Small ISO**: no bundled office suite, media player or other large apps. Chrome, extra drivers and apps download once you are online.
- **A small built-in web browser**, and **Google Chrome** with the Chrome Web Store, downloaded automatically on first connection.
- **Dolphin** file manager.
- **Branded boot**: the Guava logo and a terminal-style status area, every time.
- **Wide Wi-Fi support**: firmware for Intel, Realtek, Atheros/Qualcomm, Broadcom, MediaTek/Ralink, Marvell and TI chips, a current kernel, and a built-in *Wi-Fi Help* tool. USB tethering from Android and iPhone works for getting online.
- **Secure Boot** support (Debian-signed shim and bootloader).
- **Flatpak** ready, with the Flathub repository already added.
- **Runs on old hardware**: any 64-bit Intel Core 2 Duo (2006+) or AMD64 CPU. Compressed-RAM swap and an out-of-memory guard help 2-4 GB machines.
- **Live and private by default**: nothing is written to your drive unless you install.

## Download and verify

1. Open the [**Releases page**](https://github.com/tasmon/Guava-OS/releases/latest).
2. Download `guava-os-<version>-amd64.iso` and `SHA256SUMS`.
   *If the ISO is shown as several `.part` files, download them all and join them: Linux/macOS `cat guava-os-*.iso.part* > guava-os.iso`, Windows `copy /b file.part00 + file.part01 guava-os.iso`.*
3. Check the download is intact:
   - **Windows (PowerShell):** `Get-FileHash .\guava-os-0.2.0-alpha-amd64.iso -Algorithm SHA256`
   - **macOS:** `shasum -a 256 guava-os-0.2.0-alpha-amd64.iso`
   - **Linux:** `sha256sum -c SHA256SUMS`

   The result must match the value in `SHA256SUMS`.

## System requirements

| | Minimum | Recommended |
|---|---|---|
| **CPU** | 64-bit x86: Intel Core 2 Duo / AMD Athlon 64 X2 | Any dual-core or better from the last 10 years |
| **RAM** | 2 GB | 4 GB or more |
| **Storage** | USB stick of 4 GB or more (to run live) | 20 GB free disk space (to install) |
| **Graphics** | Anything with basic VGA/VESA output | Intel, AMD or NVIDIA GPU with 3D support |
| **Firmware** | BIOS (legacy) or UEFI, Secure Boot on or off | UEFI |
| **Internet** | Optional (needed once for Chrome and extra apps) | Broadband |

**Not supported:** 32-bit-only processors and ARM devices including Apple Silicon Macs.

## Make a bootable USB stick

Warning: this erases everything on the USB stick.

**Windows**
- [**Rufus**](https://rufus.ie): select the ISO, click *Start* and, when asked, choose **Write in DD Image mode**.
- or [**balenaEtcher**](https://etcher.balena.io): *Flash from file*, pick the stick, *Flash*.
- or [**Ventoy**](https://www.ventoy.net) (with Secure Boot, Ventoy needs its own one-time key enrolment).

**macOS**
- balenaEtcher, or in Terminal: `diskutil list`, then `diskutil unmountDisk /dev/diskN` and `sudo dd if=guava-os.iso of=/dev/rdiskN bs=4m` (replace N with your USB stick; double-check it!).

**Linux**
- `sudo dd if=guava-os-0.2.0-alpha-amd64.iso of=/dev/sdX bs=4M status=progress conv=fsync` (replace `sdX` with your stick, **not** a system disk), or use GNOME Disks > *Restore Disk Image*.

## Start your computer from the USB stick

1. Plug in the stick and restart the computer.
2. Immediately tap the one-time boot menu key:

| Brand | Boot menu key | Firmware setup key |
|---|---|---|
| Dell | F12 | F2 |
| HP | Esc, then F9 | Esc, then F10 |
| Lenovo | F12 (or Novo button) | F1 / F2 |
| ASUS | Esc or F8 | F2 / Del |
| Acer | F12 | F2 / Del |
| MSI / Gigabyte | F11 / F12 | Del |
| Samsung / Toshiba | Esc / F12 | F2 |
| Intel Mac | hold **Option (Alt)** | n/a |
| Anything else | try Esc, F12, F11, F10 | try Del, F2 |

3. Choose the USB stick (a "UEFI:" entry on UEFI machines).
4. The Guava boot menu appears for a few seconds. Leave it alone to start Guava OS, or pick **safe graphics** (black screen fix) or **failsafe**.
5. A Guava boot screen shows the logo with a status area at the bottom, then the desktop appears.

## Secure Boot

Guava OS boots with **UEFI Secure Boot enabled**. It uses Debian's shim (signed by Microsoft) and Debian's signed bootloader and kernel, so you do not need to turn Secure Boot off.

- **Kernel lockdown:** with Secure Boot on, Linux blocks unsigned kernel modules. Open-source drivers (Intel, AMD, nouveau, Wi-Fi, Bluetooth) are unaffected. Out-of-tree DKMS drivers (some Broadcom, proprietary NVIDIA) need a key enrolment (MOK) or Secure Boot off.
- **"Security Violation" or "Verification failed":** your firmware may hold old or custom keys. Reset to factory keys in firmware setup, or temporarily turn Secure Boot off, and please [report it](https://github.com/tasmon/Guava-OS/issues) with your computer's model.
- Legacy BIOS machines boot normally; Secure Boot does not apply to them.
- Secure Boot on an *installed* system depends on the preview installer (untested).

## Your first five minutes

You are signed in automatically as **guava**. If a sign-in screen appears, the username is **guava** and the password is **live** (administrator rights without a password in the live session).

**The desktop**
- **Top bar:** *Applications* menu on the left (or press the Super key), the clock in the middle, and on the right the system tray (Wi-Fi, Bluetooth, volume, battery) and the power menu.
- **Dock (bottom):** Web Browser, Files (Dolphin), Terminal, Text Editor, Get Apps, Settings. It hides when a window needs the space. Right-click an icon for options.
- **Windows:** minimize, maximize and close buttons are at the top right of every window.
- **Applications menu:** categories on the left. To switch between a list and an icon grid, open **Applications > Settings > Application Menu: List / Grid**.
- **Welcome window:** shown at first sign-in with quick tips. Reopen it from *Applications > Welcome to Guava OS*.
- **Desktop icons:** removable drives appear on the desktop; in the live session there is an **Install Guava OS** icon.

**Connect to the internet** - click the network icon in the top bar, choose your Wi-Fi and enter the password. Wired connections work automatically. As soon as you are online, Google Chrome (and, on installed systems, extra firmware) downloads in the background.

**Bluetooth** - tray icon > *Setup New Device*. **Sound** - volume icon in the tray.

**Useful shortcuts**

| Keys | Action |
|---|---|
| Super | Open the Applications menu |
| Super + E | Files |
| Super + T | Terminal |
| Alt + Tab | Switch windows |
| Alt + F4 | Close window |
| Print Screen | Take a screenshot |

## Software: what is included and how to get more

To keep the ISO small, Guava OS only includes the essentials. Everything else is one download away.

| Need | Included | Notes |
|---|---|---|
| Web browser | **Web** (Epiphany) | Small built-in browser, works offline-first and out of the box |
| Web browser (full) | **Google Chrome** | Downloaded automatically the first time you are online; then the Web Browser icon opens Chrome |
| File manager | **Files** (Dolphin) | Tabs, split view, previews, network shares, USB support |
| Terminal | **Terminal** | Full Linux command line |
| Text editor | **Text Editor** (Mousepad) | |
| Archives | **Archive Manager** | ZIP, 7z, TAR, GZ and more; right-click files in Files |
| PDFs | **Web browser** | Opens PDFs; get a dedicated reader from *Get Apps* if you prefer |
| Disks and settings | Settings, Screenshot tool | |

**Get more apps** (office suite, media players, photo editors, games, and so on):
1. **Get Apps** (in the dock): the first time you click it, it offers to download the app store (about 150 MB). After that it opens a store with Flathub and Debian apps.
2. **Flatpak** from the terminal: Flathub is already added. Example: `flatpak install flathub org.libreoffice.LibreOffice`. Browse [flathub.org](https://flathub.org).
3. **apt** (Debian packages): `sudo apt update` then `sudo apt install <name>` (for example `vlc`, `gimp`, `libreoffice`).
4. Downloaded `.deb` files install with `sudo apt install ./file.deb`. AppImage files run after you make them executable.

Not supported: Android apps, macOS apps and Snap packages. Windows programs can run through Wine or Proton for some apps (`sudo apt install wine`).

In a live session, anything you install vanishes at shutdown and uses RAM. Install Guava OS to disk before adding large programs.

**Google Chrome and the Chrome Web Store.** Google does not allow Chrome to be redistributed inside other products, so Guava OS downloads the official build directly from Google on *your* computer the first time it is online (about 110 MB). If you click the Chrome icon during setup, a small window waits and Chrome opens by itself. Progress is logged to `/var/log/guava-chrome-install.log`. Once installed, Chrome updates through Google's repository together with the rest of your system. Install extensions from chromewebstore.google.com and sign in for Google Sync.

## Wi-Fi, Bluetooth and other hardware

Guava OS uses Debian's Linux 6.12 kernel and a large set of firmware, so most Wi-Fi, Bluetooth, graphics and audio hardware from about 2006 to today works without extra steps.

**Wi-Fi chips:** Intel (iwlwifi), Realtek (rtl8xxx, rtw88, rtw89), Atheros / Qualcomm (ath9k, ath10k, ath11k, ath12k), Broadcom (brcmfmac), MediaTek (mt76, mt79), Ralink, Marvell / Libertas and TI. Regulatory data for 5 GHz and 6 GHz is included.

**If your Wi-Fi does not work**
1. Open **Applications > Wi-Fi Help**. It shows your adapter, its driver state and firmware messages. Please send that report to info@linkcore.xyz so support can be added.
2. Get online another way: plug in an **Ethernet** cable, or connect an **Android phone with USB tethering** (or an iPhone with Personal Hotspot over USB). Then Chrome and extra drivers download automatically.
3. Some chips need an out-of-tree driver that cannot be shipped in the ISO (for example older Broadcom BCM43xx `wl`, or a few Realtek USB sticks). Once online you can install it from the terminal; with Secure Boot on, the driver must be signed or Secure Boot turned off.

**Bluetooth:** BlueZ with firmware for Intel, Realtek, Qualcomm / Atheros and Broadcom adapters. Audio, keyboards, mice and gamepads work.

**Graphics:** Intel (GMA 4500 and newer), AMD Radeon (`radeon` / `amdgpu`) and NVIDIA through the open *nouveau* driver. Very old GPUs fall back to software rendering, which is slower but works. Proprietary NVIDIA drivers are not included.

**Audio, touchpads, keyboards, touchscreens:** supported. **Printers:** install `cups` from *Get Apps* or `sudo apt install cups system-config-printer` when needed.

**Extra firmware after install:** on an installed system, a background service downloads the complete firmware collection the first time you are online, so rare devices work after one more reboot.

**Virtual machines:** VirtualBox, VMware and QEMU/KVM work (SPICE guest tools included). Give the VM at least 2 GB RAM.

## Installing to your hard drive (preview)

Try the live system first. If you like it, double-click **Install Guava OS** on the desktop. The installer (Calamares) walks you through language, location, keyboard, disk and user account.

- **Back up your data first.** Partitioning is risky; the installer is a preview feature in this alpha.
- Choose *Erase disk* for a clean install, or *Manual partitioning* to keep other systems. Encryption is available.
- After installing, sign in with the account you created. Chrome and extra firmware finish downloading automatically once you are online.

If the installer fails, please open an issue with the message you saw. The live system is unaffected.

## Updating

**Live session:** changes are lost at shutdown; download the latest ISO for a newer version.

**Installed system:** run `sudo apt update && sudo apt full-upgrade` in the terminal (updates the system and Chrome), and `flatpak update` for Flatpak apps.

## Troubleshooting

**The USB stick does not start** - try another USB port (USB 2.0 on old PCs), recreate the stick with Rufus in **DD Image mode** or balenaEtcher, re-verify the checksum, and see [Secure Boot](#secure-boot).

**Black screen or no desktop** - at the boot menu choose *safe graphics*, or press Tab / e and add `nomodeset`.

**Google Chrome does not appear** - make sure you are online (network icon). Setup starts automatically and takes a few minutes. Check progress with `tail -f /var/log/guava-chrome-install.log`; retry with `sudo systemctl restart guava-chrome-install`. On hotel or airport Wi-Fi, sign in to the network first.

**Wi-Fi networks do not appear** - run *Wi-Fi Help* (see above) and use Ethernet or USB tethering meanwhile.

**Bluetooth will not pair** - put the device in pairing mode, toggle Bluetooth off and on, and if blocked run `rfkill unblock bluetooth`.

**No sound** - open *Audio Mixer* (volume icon), check the output device (HDMI vs speakers) and mute state.

**The system feels slow** - on 2 GB machines close extra tabs; zram swap is automatic. Live mode runs from the USB stick, so a USB 3.0 stick or an installed system is faster. In Chrome you can disable hardware acceleration under Settings > System.

**Boot screen or dock looks wrong** - please report it with a photo and your computer model.

## FAQ

**Why is the ISO so small?** Big apps, extra drivers and documentation are not needed to boot. They are downloaded when you ask for them.

**Can it run Windows programs?** Not natively. See [Software](#software-what-is-included-and-how-to-get-more) for Wine and Proton.

**Does it work offline?** Yes, for everything except the browser and downloads.

**What is the live password?** `live`. The live user has administrator rights in the live session only. Set your own password when you install.

**Is my data private?** Guava OS adds no telemetry or ads. Google Chrome, websites and apps you install have their own policies.

## Known limitations

- The disk installer is a preview; Secure Boot on installed systems is untested.
- Google Chrome needs one internet connection to install.
- Live changes (settings, files, installed apps) are not saved after shutdown. Persistent USB storage is on the roadmap.
- The interface language is English in this alpha.
- Out-of-tree drivers are blocked by Secure Boot's kernel lockdown unless signed.
- 32-bit-only CPUs are not supported.
- The boot screen status lines show system messages when available and short phase labels otherwise.

**Roadmap:** persistence, more languages, installer hardening, a dark mode toggle and more wallpaper packs.

## Build it yourself

Guava OS is built with Debian's `live-build` and fully scripted. You can build the ISO yourself in three ways. A build takes roughly 30-90 minutes.

### Build on Windows (PowerShell)

No GitHub download and no Linux knowledge needed. The builder runs a real Debian inside Windows (WSL 2) and copies the finished ISO to a normal Windows folder.

1. Download or clone this repository and extract it to a normal folder, for example `C:\Users\you\Guava-OS` (not inside a zip file).
2. Double-click **`build-iso-windows.cmd`**, or open PowerShell in that folder and run:

   ```powershell
   .\build-iso-windows.ps1
   ```

3. Wait. The first run installs Debian for WSL if you do not have it (one-time download; Windows may ask you to restart, then run the script again).
4. The ISO and its checksum appear in the `out` folder next to the script, and the folder opens automatically. Write the ISO to a USB stick with Rufus (DD Image mode) or balenaEtcher.

| Option | What it does |
|---|---|
| `-OutDir D:\GuavaISO` | Put the ISO in another folder |
| `-Docker` | Build with Docker Desktop instead of WSL |
| `-CleanBuildDir` | Delete the temporary Linux build files afterwards to free disk space |
| `-BundleChrome` | Private builds only: put Google Chrome inside the ISO (do not share that ISO) |

Needs Windows 10 (version 2004 or later) or Windows 11, about 25 GB of free disk space and 8 GB of RAM (6 GB works if you close other programs). If PowerShell says scripts are disabled, use the `.cmd` file, which takes care of that.

### Build on GitHub (automatic)

Every push to `main` runs the *Build Guava OS ISO* workflow and publishes the ISO to Releases (see `.github/workflows/build.yml`). You can also start it from the *Actions* tab > *Run workflow*.

### Build on Linux

You need Debian 13 (a real install, a VM, or a `debian:trixie` container run with `--privileged`), root access, about 20 GB free disk space and an internet connection (the theme and icons are fetched from GitHub during the build).

```
sudo apt update
sudo apt install apt-utils live-build debootstrap squashfs-tools xorriso mtools dosfstools \
  syslinux syslinux-common isolinux grub-pc-bin grub-efi-amd64-bin librsvg2-bin curl \
  python3 python3-numpy python3-scipy python3-pil python3-cairosvg fonts-inter debian-archive-keyring
git clone https://github.com/tasmon/Guava-OS.git
cd Guava-OS
sudo ./build.sh
```

The finished ISO and its checksum land in `out/`. In `build.log`, look for `Secure Boot support enabled`, `boot menus written` and the `Package list: N kept, M skipped` line.

**Private build with Chrome inside:** `GUAVA_BUNDLE_CHROME=1 sudo -E ./build.sh`. Use only for your own machines; do not publish that ISO.

## Project layout and customising

```
build.sh                         one-command build (Linux)
build-iso-windows.ps1 / .cmd     one-command build on Windows (WSL 2 or Docker)
VERSION                          release version
packages.txt                     every package in the image (edit this to add or remove software)
auto/config                      live-build settings (kernel, bootloader, compression)
config/hooks/live/               theme build, branding, desktop, Secure Boot and boot-menu scripts
config/includes.chroot_after_packages/
  etc/                           Chrome policy, login screen, zram, Chrome installer service
  usr/share/guava/               start page, logo, boot-menu background
  usr/share/guava/skel-config/   default desktop settings for new users (panel, dock, theme, shortcuts)
  usr/share/plymouth/themes/guava/   boot screen theme
  usr/local/bin/, usr/local/sbin/    Guava helper scripts
tools/                           generators for wallpapers, window theme and boot images; package filter
.github/workflows/build.yml      automatic ISO build and release
```

Common tweaks: edit `packages.txt`; change panel and dock layout in `usr/share/guava/skel-config/`; make new wallpapers with `tools/make-wallpapers.py`; change the accent colour in `config/hooks/live/0040-guava-theme.hook.chroot` and the skel settings (pick another `io.elementary.stylesheet.<colour>`).

Contributions and bug reports are welcome through [Issues](https://github.com/tasmon/Guava-OS/issues).

## Licences and trademarks

- The Guava OS build scripts, configuration and artwork are released under the [MIT licence](LICENSE).
- The ISO contains many third-party packages (Linux kernel, XFCE components, Plank and others), each under its own open-source or redistributable licence. Licence texts are in `/usr/share/doc/*/copyright` inside the system, and source code is available from the Debian archive (sources.debian.org).
- The GTK stylesheet and icon theme come from the elementary OS project (GPL-3.0) and are built from source during the ISO build. "elementary" is a trademark of elementary, Inc.; Guava OS is not affiliated with it. Dolphin is part of KDE (GPL), and the Web browser is GNOME Web (Epiphany, GPL).
- **Google Chrome** and **Chrome** are trademarks of Google LLC. Chrome is downloaded from Google by the user's computer and is subject to Google's Terms of Service. Guava OS is not affiliated with or endorsed by Google, Debian or the XFCE project. Debian is a registered trademark of Software in the Public Interest, Inc.
- Secure Boot uses the shim bootloader (signed by Microsoft) and GRUB, both distributed by Debian.
- Some firmware in the image is non-free but redistributable.

---

<div align="center">

**Support:** [info@linkcore.xyz](mailto:info@linkcore.xyz) &nbsp;|&nbsp; **Website:** [linkcore.xyz](https://linkcore.xyz)

Guava OS &mdash; created by **Tasmon Islam**

</div>
