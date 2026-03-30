$c = Get-Content 'C:\Users\Administrator\.openclaw\workspace\memory\cron-retry-counter.json' | ConvertFrom-Json
$c.lastRunAt = [DateTimeOffset]::Now.ToUnixTimeMilliseconds()
$c | ConvertTo-Json -Compress | Set-Content 'C:\Users\Administrator\.openclaw\workspace\memory\cron-retry-counter.json' -Encoding UTF8