param([string]$File="rank.gz",[int]$Workers=6,[int]$Limit=6)
$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'Division.cs') -CompilerOptions '/optimize+'
[Division]::Run((Resolve-Path -LiteralPath $File).Path,$Workers,$Limit)
