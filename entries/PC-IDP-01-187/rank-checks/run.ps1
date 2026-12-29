param([string]$File="cores.gz",[int]$Workers=8,[int]$Limit=6,[int]$BruteThrough=4,[int]$Sample=503)
$ErrorActionPreference='Stop'
Add-Type -Path (Join-Path $PSScriptRoot 'RankCheck.cs') -CompilerOptions '/optimize+'
[RankCheck]::Run((Resolve-Path -LiteralPath $File).Path,$Workers,$Limit,$BruteThrough,$Sample)
