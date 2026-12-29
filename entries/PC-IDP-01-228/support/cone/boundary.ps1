param([string]$File="rank.gz",[int]$Workers=6,[int]$Limit=6)
$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'BoundaryCone.cs') -CompilerOptions '/optimize+'
[BoundaryCone]::Run((Resolve-Path -LiteralPath $File).Path,$Workers,$Limit)
