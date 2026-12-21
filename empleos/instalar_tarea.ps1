# Programa el bot en esta PC. Windows lo llama cada hora, pero solo trabaja una vez al dia (si ya corrio hoy, sale al instante).
#   .\instalar_tarea.ps1
# Asi, si la PC estaba apagada o sin internet, corre apenas se pueda.
# Solo lee SERVIR (plazas y practicas), que no responde a GitHub. Los anuncios de gob.pe los revisa GitHub Actions.
# Para quitarla: .\desinstalar_tarea.ps1

$carpeta = $PSScriptRoot
# Ruta REAL de Python (no el acceso directo de la tienda de Windows, que a veces falla dentro de una tarea programada)
$python = (& python -c "import sys; print(sys.executable)").Trim()
# pythonw no abre ventana negra; si no existe se usa python normal
$pythonw = Join-Path (Split-Path $python) 'pythonw.exe'
if (Test-Path $pythonw) { $python = $pythonw }

$accion = New-ScheduledTaskAction -Execute $python -Argument 'bot.py --sin-gobpe --sin-paginas' -WorkingDirectory $carpeta
$disparador = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Hours 1)
$ajustes = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
    -ExecutionTimeLimit (New-TimeSpan -Hours 1) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName 'UniNexo Bot Empleos' -Action $accion -Trigger $disparador -Settings $ajustes `
    -Description 'Lee SERVIR una vez al dia, publica las plazas en uninexo.link y avisa por Telegram.' -Force | Out-Null

Write-Host 'Listo: el bot corre una vez al dia, apenas la PC este prendida y con internet.'
Write-Host 'Para probarlo ya mismo:  Start-ScheduledTask -TaskName "UniNexo Bot Empleos"'
