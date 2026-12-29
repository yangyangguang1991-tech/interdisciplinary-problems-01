$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Ports38.cs') -CompilerOptions '/optimize','/checked'
[Ports38]::Run(5)
[Ports38]::Run(6)
