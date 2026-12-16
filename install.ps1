# Copies the AIs into the game's AI folder. Run it again after every change; the game reads the files at match start.
$source = Join-Path $PSScriptRoot "ai"
$root = Join-Path $HOME "Games\Age of Empires 2 DE"
$folders = Get-ChildItem $root -Directory | Where-Object { $_.Name -match '^[1-9]\d+$' } |
    ForEach-Object { Join-Path $_.FullName "resources\_common\ai" } | Where-Object { Test-Path $_ }
if (-not $folders) { throw "No AI folder found under $root. Start the game once, then try again." }
foreach ($folder in $folders) {
    Get-ChildItem $source -Directory | ForEach-Object { Join-Path $folder $_.Name } | Where-Object { Test-Path $_ } |
        Remove-Item -Recurse  # our own folders, so renamed files don't stay behind
    Copy-Item "$source\*" $folder -Recurse -Force
    Write-Host "Installed to $folder"
}
