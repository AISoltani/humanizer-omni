# Install Humanizer Omni into every AI tool on this computer (Windows PowerShell).
# Options: -- --all --mcp --cli --list --uninstall
Set-Location -Path $PSScriptRoot
if (Get-Command py -ErrorAction SilentlyContinue) { py -3 install.py @args; exit $LASTEXITCODE }
if (Get-Command python -ErrorAction SilentlyContinue) { python install.py @args; exit $LASTEXITCODE }
Write-Error "Python 3.8 or newer is required: https://www.python.org/downloads/"
exit 1
