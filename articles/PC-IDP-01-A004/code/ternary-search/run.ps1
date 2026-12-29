$ErrorActionPreference='Stop'
$homeDir=$PSScriptRoot
Add-Type -Path (Join-Path $homeDir 'census.cs') -CompilerOptions '/optimize'
Add-Type -Path (Join-Path $homeDir 'walsh.cs') -CompilerOptions '/optimize'
[Fast243]::Prefix=Join-Path $homeDir 'trial-'
[Fast243]::Run()
[Fast243]::Phases()
[Walsh243]::Check((Join-Path $homeDir 'trial-hits.txt'))
foreach($part in 'hits.txt','pass.txt'){
    $old=[System.IO.File]::ReadAllText((Join-Path $homeDir $part))
    $new=[System.IO.File]::ReadAllText((Join-Path $homeDir ('trial-'+$part)))
    if($old.Replace("`r",'') -cne $new.Replace("`r",'')){throw "Mismatch $part"}
    Write-Output "Verified $part"
}
