# OpenClaw Daily Cleanup Script
# 运行时间: 每天 24:00
# 清理内容: 临时文件、缓存、旧会话、媒体垃圾

$logFile = "C:\Users\Administrator\.openclaw\logs\cleanup-$(Get-Date -Format 'yyyy-MM-dd').log"

function Write-Log {
    param($msg)
    $ts = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    "$ts $msg" | Tee-Object -FilePath $logFile -Append
}

Write-Log "=== 开始每日清理 ==="

# 1. 清理 media/inbound 超过7天的文件
$mediaDir = "C:\Users\Administrator\.openclaw\media\inbound"
if (Test-Path $mediaDir) {
    $oldFiles = Get-ChildItem $mediaDir -File -Recurse | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-7) }
    $count = ($oldFiles | Measure-Object).Count
    $size = [math]::Round(($oldFiles | Measure-Object -Property Length -Sum).Sum / 1MB, 2)
    $oldFiles | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Log "清理 media/inbound: 删除 $count 个文件, 释放 $size MB"
}

# 2. 清理 sessions 目录下的 .deleted 和 .reset 垃圾文件
$sessionsDir = "C:\Users\Administrator\.openclaw\agents\main\sessions"
if (Test-Path $sessionsDir) {
    $garbage = Get-ChildItem $sessionsDir -File | Where-Object { $_.Name -match '\.(deleted|reset|lock)$' }
    $gc = ($garbage | Measure-Object).Count
    $gs = [math]::Round(($garbage | Measure-Object -Property Length -Sum).Sum / 1MB, 2)
    $garbage | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Log "清理 sessions 垃圾: 删除 $gc 个文件, 释放 $gs MB"
}

# 3. 清理 completions 临时文件
$completionsDir = "C:\Users\Administrator\.openclaw\completions"
if (Test-Path $completionsDir) {
    $oldComp = Get-ChildItem $completionsDir -File -Recurse | Where-Object { $_.LastWriteTime -lt (Get-Date).AddDays(-3) }
    $cc = ($oldComp | Measure-Object).Count
    $cs = [math]::Round(($oldComp | Measure-Object -Property Length -Sum).Sum / 1MB, 2)
    $oldComp | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Log "清理 completions: 删除 $cc 个文件, 释放 $cs MB"
}

# 4. 清理 openclaw 日志（超过30天的）
$logsDir = "C:\Users\Administrator\.openclaw\logs"
if (Test-Path $logsDir) {
    $oldLogs = Get-ChildItem $logsDir -File | Where-Object { $_.Name -match 'openclaw-\d{4}-\d{2}-\d{2}\.log' -and $_.LastWriteTime -lt (Get-Date).AddDays(-30) }
    $lc = ($oldLogs | Measure-Object).Count
    $ls = [math]::Round(($oldLogs | Measure-Object -Property Length -Sum).Sum / 1MB, 2)
    $oldLogs | Remove-Item -Force -ErrorAction SilentlyContinue
    Write-Log "清理旧日志: 删除 $lc 个文件, 释放 $ls MB"
}

Write-Log "=== 清理完成 ==="
