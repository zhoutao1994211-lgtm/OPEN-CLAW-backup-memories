$imgPath = "C:\Users\Administrator\.openclaw\media\inbound\22f47e02-415c-4da1-83bc-540959886f92.jpg"
$tmpPath = "C:\Users\Administrator\.openclaw\media\outbound\upload_resp.txt"

$hosts = @(
    "https://litterbox.catbox.moe/resources/intern.php",
    "https://tmpfiles.org/api/v1/upload",
    "https://file.io"
)

$wc = New-Object System.Net.WebClient
$wc.Headers.Add("User-Agent", "Mozilla/5.0")

foreach ($url in $hosts) {
    try {
        $resp = $wc.UploadFile($url, "POST", $imgPath)
        $result = [System.Text.Encoding]::UTF8.GetString($resp)
        "$url : $result" | Out-File -FilePath $tmpPath -Encoding utf8 -Append
        "$url : SUCCESS" | Out-File -FilePath $tmpPath -Encoding utf8 -Append
    } catch {
        "$url : ERROR: $($_.Exception.Message)" | Out-File -FilePath $tmpPath -Encoding utf8 -Append
    }
}
Write-Output "Done"
