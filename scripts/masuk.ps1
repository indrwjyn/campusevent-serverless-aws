# Kredensial sementara, tanpa access key permanen
aws login
aws configure export-credentials --format powershell | Invoke-Expression
