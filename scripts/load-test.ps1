param([Parameter(Mandatory)][string]$Url)
# Hanya untuk endpoint milik sendiri
uv run --project app python scripts/loadtest.py $Url -d 60 -c 30
