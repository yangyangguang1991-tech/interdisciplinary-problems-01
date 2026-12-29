$ErrorActionPreference = 'Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'r23eight-six.cs') -CompilerOptions '/optimize'
Add-Type -Path (Join-Path $PSScriptRoot 'r23dual.cs') -CompilerOptions '/optimize'
[Six]::Run()
[Dual729]::Run()
