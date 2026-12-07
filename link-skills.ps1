# Collega ogni skill di .agents\skills a Claude Code e Codex tramite directory junction.
# Uso: powershell -ExecutionPolicy Bypass -File link-skills.ps1
# Rilanciare dopo aver aggiunto o rimosso una skill. Le modifiche ai file non richiedono di rilanciarlo.

$ErrorActionPreference = 'Stop'

$Src = (Resolve-Path (Join-Path $PSScriptRoot '.agents\skills')).Path.TrimEnd('\')

$Targets = @(
    (Join-Path $HOME '.claude\skills'),   # Claude Code (globale)
    (Join-Path $HOME '.agents\skills')    # Codex (globale)
)

function Get-LinkTarget($item) {
    if ($item.LinkType -in 'Junction', 'SymbolicLink') { return ([string]($item.Target | Select-Object -First 1)).TrimEnd('\') }
    return $null
}

# Rimuove solo il collegamento, mai il contenuto della cartella a cui punta
function Remove-Link($path) { cmd /c rmdir "$path" | Out-Null }

$skills = Get-ChildItem -LiteralPath $Src -Directory | Where-Object {
    if (Test-Path -LiteralPath (Join-Path $_.FullName 'SKILL.md')) { $true }
    else { Write-Warning "Saltata '$($_.Name)': manca SKILL.md"; $false }
}

foreach ($dir in $Targets) {
    Write-Host "`n== $dir" -ForegroundColor Cyan
    New-Item -ItemType Directory -Force -Path $dir | Out-Null

    # Link orfani: puntano alla sorgente ma la skill non esiste piu'
    Get-ChildItem -LiteralPath $dir -Force -Directory | ForEach-Object {
        $t = Get-LinkTarget $_
        if ($t -and $t.StartsWith("$Src\", 'OrdinalIgnoreCase') -and -not (Test-Path -LiteralPath $t)) {
            Remove-Link $_.FullName
            Write-Host "  rimosso link orfano: $($_.Name)" -ForegroundColor Yellow
        }
    }

    foreach ($skill in $skills) {
        $link = Join-Path $dir $skill.Name

        if (Test-Path -LiteralPath $link) {
            $item = Get-Item -LiteralPath $link -Force
            $t = Get-LinkTarget $item
            if (-not $t) {
                Write-Warning "  '$($skill.Name)' e' una cartella reale, non un link: non la tocco. Eliminala a mano e rilancia."
                continue
            }
            if ($t -ieq $skill.FullName) { Write-Host "  ok        $($skill.Name)"; continue }
            Remove-Link $link
        }

        New-Item -ItemType Junction -Path $link -Target $skill.FullName | Out-Null
        Write-Host "  collegata $($skill.Name)" -ForegroundColor Green
    }
}
