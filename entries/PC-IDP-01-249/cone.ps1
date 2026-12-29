param([int]$Workers=4)
$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'ConeTest.cs') -CompilerOptions '/optimize+','/checked+'
[ConeTest]::Run((Join-Path $PSScriptRoot 'graphs.txt'),$Workers)
