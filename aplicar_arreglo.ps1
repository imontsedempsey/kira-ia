# Aplica el arreglo de Kira y revisa que todo funcione.
# Uso (en PowerShell, dentro de C:\kira):   powershell -ExecutionPolicy Bypass -File .\aplicar_arreglo.ps1
$ErrorActionPreference = "Stop"
Set-Location C:\kira
$env:PYTHONUTF8 = "1"
Write-Host "1. Activando el entorno virtual..."
. .\.venv\Scripts\Activate.ps1
Write-Host "2. Revisando que los archivos compilen..."
python -m compileall -q backend
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: algun archivo tiene un error de sintaxis." -ForegroundColor Red; exit 1 }
Write-Host "3. Corriendo las pruebas..."
python -m pytest -q
if ($LASTEXITCODE -ne 0) { Write-Host "ERROR: fallo alguna prueba. Copia el mensaje y envialo." -ForegroundColor Red; exit 1 }
Write-Host "Listo: todo funciona. Ahora inicia Kira con:  python -m backend.app" -ForegroundColor Green
