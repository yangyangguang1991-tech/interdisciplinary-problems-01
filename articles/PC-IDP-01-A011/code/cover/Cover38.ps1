$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Cover38.cs') -CompilerOptions '/optimize','/checked'
[Cover38]::Run(4)
[Cover38]::Run(5)
