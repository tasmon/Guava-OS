#!/usr/bin/env bash
# Guava OS - ISO build script.
# Run as root on Debian 13 (or inside a debian:trixie container):  ./build.sh
set -euo pipefail
cd "$(dirname "$0")"

if [ "$(id -u)" -ne 0 ]; then
  echo 'Please run as root:  sudo ./build.sh' >&2
  exit 1
fi

VERSION=$(tr -d '[:space:]' < VERSION)
OVERLAY=config/includes.chroot_after_packages
SUITE=trixie

# Make sure scripts are executable (zip/web uploads can drop the executable bit).
chmod +x auto/config auto/clean config/hooks/live/*.hook.* $OVERLAY/usr/local/bin/* $OVERLAY/usr/local/sbin/* tools/*.py tools/*.sh 2>/dev/null || true

# Bake the version number into the image.
mkdir -p $OVERLAY/usr/share/guava
echo $VERSION > $OVERLAY/usr/share/guava/VERSION

# Generate the artwork so the repository stays text-only (old images are removed first).
rm -rf $OVERLAY/usr/share/backgrounds/guava
python3 tools/make-wallpapers.py       || echo 'WARNING: wallpaper generation failed.' >&2
python3 tools/make-plymouth-assets.py  || echo 'WARNING: boot splash generation failed.' >&2
python3 tools/make-xfwm4-theme.py      || echo 'WARNING: window theme generation failed.' >&2

# Build the package list, skipping any package missing from the target release.
APT=/tmp/guava-apt
mkdir -p $APT/state/lists/partial $APT/cache/archives/partial
cat > $APT/sources.list <<EOF
deb [signed-by=/usr/share/keyrings/debian-archive-keyring.gpg] http://deb.debian.org/debian $SUITE main contrib non-free non-free-firmware
EOF
APT_OPTS="-o Dir::Etc::sourcelist=$APT/sources.list -o Dir::Etc::sourceparts=/dev/null -o Dir::State=$APT/state -o Dir::Cache=$APT/cache"
mkdir -p config/package-lists
if apt-get $APT_OPTS update -qq 2>/dev/null; then
  python3 tools/filter-packages.py packages.txt --check -- $APT_OPTS > config/package-lists/guava.list.chroot
else
  echo 'WARNING: could not read the package index; using packages.txt as is.' >&2
  python3 tools/filter-packages.py packages.txt > config/package-lists/guava.list.chroot
fi

# Optional private build with Google Chrome baked in (do NOT publish such an ISO):
#   GUAVA_BUNDLE_CHROME=1 sudo -E ./build.sh
rm -f $OVERLAY/etc/guava-bundle-chrome
if [ "${GUAVA_BUNDLE_CHROME:-0}" = "1" ]; then
  touch $OVERLAY/etc/guava-bundle-chrome
fi

lb clean || true

# live-build allows only ONE includes.chroot* directory, so make sure no stray copy exists.
rm -rf config/includes.chroot config/includes.chroot_before_packages

lb config
lb build 2>&1 | tee build.log

ISO=$(ls -1 *.iso 2>/dev/null | head -n1 || true)
if [ -z "$ISO" ]; then
  echo 'Build finished but no ISO was produced.' >&2
  exit 1
fi
mkdir -p out
mv "$ISO" out/guava-os-$VERSION-amd64.iso
( cd out && sha256sum guava-os-$VERSION-amd64.iso > SHA256SUMS )
echo "Done: out/guava-os-$VERSION-amd64.iso"
