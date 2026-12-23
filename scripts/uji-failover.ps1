param([Parameter(Mandatory)][string]$Url)
while ($true) { curl.exe -s -o NUL -w '%{http_code} ' $Url; Start-Sleep 1 }
