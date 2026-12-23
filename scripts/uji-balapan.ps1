param([Parameter(Mandatory)][string]$Group)
$env:AWS_RETRY_MODE = "adaptive"
$env:AWS_MAX_ATTEMPTS = "20"
uv run --project app python scripts/race_test.py --function "ce-$Group-register" --table "ce-$Group-table" --region ap-southeast-3 --keep
