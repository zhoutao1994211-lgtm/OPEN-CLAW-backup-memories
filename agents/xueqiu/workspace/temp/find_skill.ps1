Get-ChildItem -Path "C:\Users\Administrator" -Recurse -Filter "pdf-smart-tool*" -Directory -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
