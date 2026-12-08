<#
.SYNOPSIS
  Builds the Guava OS ISO on Windows (no GitHub download needed).

.DESCRIPTION
  Uses WSL 2 (a real Debian running inside Windows) by default, or Docker Desktop with -Docker.
  The project is copied into the Linux side, built there, and the finished ISO is copied back
  to a normal Windows folder.

  First run: installs Debian for WSL if you do not have it (one-time download, may ask for a reboot).
  A build takes roughly 30-90 minutes and needs about 25 GB of free disk space.

.EXAMPLE
  .\build-iso-windows.ps1
  .\build-iso-windows.ps1 -OutDir D:\GuavaISO
  .\build-iso-windows.ps1 -Docker

.NOTES
  Guava OS - Support: info@linkcore.xyz - https://linkcore.xyz - Created by Tasmon Islam
#>
[CmdletBinding()]
param(
  # Folder that contains build.sh (default: the folder this script is in).
  [string]$ProjectDir = $PSScriptRoot,
  # Where the finished ISO is placed.
  [string]$OutDir = (Join-Path $PSScriptRoot 'out'),
  # WSL distribution to build in.
  [string]$Distro = 'Debian',
  # Use Docker Desktop instead of WSL.
  [switch]$Docker,
  # Delete the Linux-side build folder afterwards to free disk space.
  [switch]$CleanBuildDir,
  # PRIVATE builds only: bake Google Chrome into the ISO (do not publish such an ISO).
  [switch]$BundleChrome
)

$ErrorActionPreference = 'Stop'

function Info($m) { Write-Host "==> $m" -ForegroundColor Magenta }
function Warn($m) { Write-Host "WARNING: $m" -ForegroundColor Yellow }
function Fail($m) { Write-Host "ERROR: $m" -ForegroundColor Red; exit 1 }

Write-Host ''
Write-Host '  Guava OS - Windows ISO builder' -ForegroundColor Magenta
Write-Host '  Support: info@linkcore.xyz   Website: linkcore.xyz' -ForegroundColor DarkGray
Write-Host ''

# ---------- checks ----------
$ProjectDir = (Resolve-Path $ProjectDir).Path
if (-not (Test-Path (Join-Path $ProjectDir 'build.sh'))) {
  Fail "build.sh not found in $ProjectDir. Run this script from the Guava-OS folder (or pass -ProjectDir)."
}
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null
$OutDir = (Resolve-Path $OutDir).Path

try {
  $sysDrive = $env:SystemDrive.TrimEnd(':')
  $freeGB = [math]::Round((Get-PSDrive -Name $sysDrive).Free / 1GB, 1)
  if ($freeGB -lt 25) { Warn "Only $freeGB GB free on ${sysDrive}: - the build needs about 25 GB." }
} catch { }
try {
  $ramGB = [math]::Round((Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory / 1GB, 1)
  if ($ramGB -lt 6) { Warn "This PC has $ramGB GB RAM. 8 GB or more is recommended; close other programs while building." }
} catch { }

$bundle = '0'
if ($BundleChrome) { $bundle = '1'; Warn 'Private build: Google Chrome will be inside the ISO. Do not share or publish it.' }

# The Linux-side build script (LF line endings are enforced when it is written).
$buildScript = @'
#!/bin/bash
set -e
export DEBIAN_FRONTEND=noninteractive
echo "Build host: $(. /etc/os-release; echo $PRETTY_NAME)"
apt-get update
apt-get install -y --no-install-recommends apt-utils live-build debootstrap squashfs-tools xorriso mtools dosfstools \
  syslinux syslinux-common isolinux grub-pc-bin grub-efi-amd64-bin grub-common librsvg2-bin git curl ca-certificates \
  xz-utils coreutils gnupg debian-archive-keyring python3 python3-numpy python3-scipy python3-pil python3-cairosvg \
  fonts-inter fonts-dejavu-core

BUILD=@@BUILD@@
rm -rf "$BUILD"
mkdir -p "$BUILD"
cp -a "@@SRC@@/." "$BUILD/"
cd "$BUILD"

# Windows checkouts may have CRLF line endings, which break shell scripts - strip them.
find . -type f -not -path './.git/*' -not -name '*.png' -not -name '*.jpg' -not -name '*.zip' -not -name '*.iso' \
  -exec sed -i 's/\r$//' {} +

export GUAVA_BUNDLE_CHROME=@@BUNDLE@@
bash ./build.sh

mkdir -p "@@OUT@@"
cp -v out/* "@@OUT@@/"
echo "BUILD_OK"
'@

function Write-LfFile($path, $text) {
  $text = $text.Replace("`r`n", "`n")
  [System.IO.File]::WriteAllText($path, $text, (New-Object System.Text.UTF8Encoding $false))
}

$started = Get-Date

if ($Docker) {
  # ---------- Docker mode ----------
  if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { Fail 'Docker was not found. Install Docker Desktop, start it, and try again (or run without -Docker to use WSL).' }
  & docker info *> $null
  if ($LASTEXITCODE -ne 0) { Fail 'Docker is installed but not running. Start Docker Desktop and try again.' }

  $tmp = Join-Path $env:TEMP ('guava-build-' + [guid]::NewGuid().ToString('N'))
  New-Item -ItemType Directory -Force -Path $tmp | Out-Null
  $script = $buildScript.Replace('@@BUILD@@', '/build').Replace('@@SRC@@', '/project').Replace('@@OUT@@', '/out').Replace('@@BUNDLE@@', $bundle)
  Write-LfFile (Join-Path $tmp 'run.sh') $script

  Info 'Building inside a debian:trixie container (this takes a while)...'
  & docker run --rm --privileged `
    -v "${ProjectDir}:/project:ro" `
    -v "${OutDir}:/out" `
    -v "${tmp}:/scripts:ro" `
    debian:trixie bash /scripts/run.sh
  $code = $LASTEXITCODE
  Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
  if ($code -ne 0) { Fail "The build failed (docker exit code $code). Scroll up for the first error, or send the output to info@linkcore.xyz." }
}
else {
  # ---------- WSL mode ----------
  if (-not (Get-Command wsl.exe -ErrorAction SilentlyContinue)) {
    Fail "WSL is not available. Open PowerShell as Administrator, run:  wsl --install  then restart Windows and run this script again."
  }

  function Get-WslDistros {
    $old = [Console]::OutputEncoding
    [Console]::OutputEncoding = [System.Text.Encoding]::Unicode
    try { $out = & wsl.exe -l -q 2>$null } finally { [Console]::OutputEncoding = $old }
    @($out | ForEach-Object { ($_ -replace "`0", '').Trim() } | Where-Object { $_ })
  }

  $distros = Get-WslDistros
  if ($distros -notcontains $Distro) {
    Info "Installing '$Distro' for WSL (one-time download, a few minutes)..."
    & wsl.exe --set-default-version 2 *> $null
    & wsl.exe --install -d $Distro --no-launch
    if ($LASTEXITCODE -ne 0) {
      Fail "Could not install '$Distro'. Open PowerShell as Administrator, run:  wsl --install -d $Distro  restart if asked, open $Distro once from the Start menu, then run this script again."
    }
    $launcher = Get-Command ($Distro.ToLower() + '.exe') -ErrorAction SilentlyContinue
    if ($launcher) { & $launcher.Source install --root }
    $distros = Get-WslDistros
    if ($distros -notcontains $Distro) {
      Fail "'$Distro' is installed but not ready yet. Open $Distro from the Start menu once (create a user when asked), then run this script again."
    }
  }

  # WSL 2 is required (WSL 1 cannot run the image builder).
  $old = [Console]::OutputEncoding
  [Console]::OutputEncoding = [System.Text.Encoding]::Unicode
  try { $verList = (& wsl.exe -l -v 2>$null) -join "`n" } finally { [Console]::OutputEncoding = $old }
  $verList = $verList -replace "`0", ''
  if ($verList -match "(?m)^\s*\*?\s*$([regex]::Escape($Distro))\s+\S+\s+1\s*$") {
    Info "Converting '$Distro' to WSL 2..."
    & wsl.exe --set-version $Distro 2
  }

  function ConvertTo-WslPath([string]$p) {
    $r = & wsl.exe -d $Distro -u root -- wslpath -a ($p.Replace('\', '/'))
    if ($LASTEXITCODE -ne 0) { Fail "Could not translate the path $p for WSL." }
    return ($r | Select-Object -First 1).Trim()
  }

  $srcWsl = ConvertTo-WslPath $ProjectDir
  $outWsl = ConvertTo-WslPath $OutDir

  $tmp = Join-Path $env:TEMP ('guava-build-' + [guid]::NewGuid().ToString('N'))
  New-Item -ItemType Directory -Force -Path $tmp | Out-Null
  $script = $buildScript.Replace('@@BUILD@@', '/root/guava-build').Replace('@@SRC@@', $srcWsl).Replace('@@OUT@@', $outWsl).Replace('@@BUNDLE@@', $bundle)
  Write-LfFile (Join-Path $tmp 'run.sh') $script
  $scriptWsl = ConvertTo-WslPath (Join-Path $tmp 'run.sh')

  Info "Building in WSL ($Distro). This takes a while - the screen will scroll a lot; that is normal."
  & wsl.exe -d $Distro -u root -- bash $scriptWsl
  $code = $LASTEXITCODE
  Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue

  if ($CleanBuildDir) {
    Info 'Removing the temporary Linux build folder...'
    & wsl.exe -d $Distro -u root -- rm -rf /root/guava-build
  }
  if ($code -ne 0) { Fail "The build failed (exit code $code). Scroll up for the first 'E:' line, or send the output to info@linkcore.xyz." }
}

# ---------- result ----------
$iso = Get-ChildItem -Path $OutDir -Filter 'guava-os-*.iso' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
if (-not $iso) { Fail "The build finished but no ISO was found in $OutDir." }

$elapsed = [math]::Round(((Get-Date) - $started).TotalMinutes)
Write-Host ''
Info "Done in about $elapsed minutes."
$hash = (Get-FileHash -Algorithm SHA256 $iso.FullName).Hash.ToLower()
Write-Host ("  ISO:     " + $iso.FullName)
Write-Host ("  Size:    " + [math]::Round($iso.Length / 1MB) + ' MB')
Write-Host ("  SHA-256: " + $hash)
Write-Host ''
Write-Host '  Next: write it to a USB stick with Rufus (choose "DD Image mode") or balenaEtcher.' -ForegroundColor DarkGray
try { Start-Process explorer.exe $OutDir } catch { }
