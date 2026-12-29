# Cover enumeration

Use PowerShell 7 in this directory. This is an extended check. Existing log files record reference data. Both cover sizes and both port sizes were recomputed with checked integer arithmetic.

~~~powershell
Add-Type -Path ./Cover38.cs -CompilerOptions '/optimize','/checked'
Add-Type -Path ./Ports38.cs -CompilerOptions '/optimize','/checked'
[Cover38]::Run(4)
[Cover38]::Run(5)
[Ports38]::Run(5)
[Ports38]::Run(6)
python checks38.py
~~~
