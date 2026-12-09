$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$htmlPath = (Join-Path $root "GA9-38010-AA1-MiguelAngelMurciaYague.html") -replace '\\','/'
$pdfPath  = Join-Path $root "GA9-38010-AA1-MiguelAngelMurciaYague.pdf"
$tmpProfile = Join-Path $env:TEMP ("chrome_pdf_qa_" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force -Path $tmpProfile | Out-Null

try {
    & "C:\Program Files\Google\Chrome\Application\chrome.exe" `
        "--headless=new" `
        "--disable-gpu" `
        "--user-data-dir=$tmpProfile" `
        "--no-pdf-header-footer" `
        "--print-to-pdf=$pdfPath" `
        "file:///$htmlPath" | Out-Null
}
finally {
    Start-Sleep -Milliseconds 500
    Remove-Item -Recurse -Force $tmpProfile -ErrorAction SilentlyContinue
}

if (-not (Test-Path $pdfPath)) {
    throw "No se generó el archivo PDF en $pdfPath"
}
$item = Get-Item $pdfPath
Write-Host "[OK] PDF exportado exitosamente ($($item.Length) bytes): $($item.FullName)"
