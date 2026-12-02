# Installer otomatis JawaPy untuk Windows (PowerShell)
$ErrorActionPreference = "Stop"

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Error "Python ora ketemu! Pastikan Python 3.10+ sudah terpasang dan masuk PATH."
    exit 1
}

Write-Host "Menginstall JawaPy dalam mode editable..." -ForegroundColor Cyan
python -m pip install -e .
if ($LASTEXITCODE -ne 0) {
    exit $LASTEXITCODE
}

# Deteksi folder Scripts yang benar-benar berisi jawa.exe (global/venv atau user site)
$scriptsDir = python -c @"
import os, sysconfig
candidates = [
    sysconfig.get_path('scripts'),
    sysconfig.get_path('scripts', f'{os.name}_user'),
]
for path in candidates:
    if path and os.path.isfile(os.path.join(path, 'jawa.exe')):
        print(path)
        break
"@

if (-not $scriptsDir) {
    Write-Warning "jawa.exe ora ketemu otomatis. Coba cek hasil instalasi pip di atas."
    exit 0
}

$scriptsDir = $scriptsDir.Trim()
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")

if ($userPath -notlike "*$scriptsDir*") {
    $newPath = if ([string]::IsNullOrWhiteSpace($userPath)) { $scriptsDir } else { "$userPath;$scriptsDir" }
    [Environment]::SetEnvironmentVariable("Path", $newPath, "User")
    Write-Host "Menambahkan '$scriptsDir' ke User PATH Windows." -ForegroundColor Green
} else {
    Write-Host "'$scriptsDir' sudah ada di User PATH." -ForegroundColor DarkGray
}

# Aktifkan langsung untuk sesi terminal yang sedang berjalan
if ($env:Path -notlike "*$scriptsDir*") {
    $env:Path += ";$scriptsDir"
}

Write-Host "Selesai! Versi terpasang:" -ForegroundColor Green
& (Join-Path $scriptsDir "jawa.exe") --version
