param([string[]]$Names)
$dir = "C:\Users\us\Videos\saphen\flyers"
$chrome = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$profile = Join-Path $dir ".render-profile"
foreach ($n in $Names) {
    $html = Join-Path $dir "$n.html"
    $png = Join-Path $dir "$n.png"
    $url = "file:///" + ($html -replace '\\', '/')
    $cargs = @("--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
              "--window-size=1080,1350", "--virtual-time-budget=10000", "`"--user-data-dir=$profile`"",
              "--allow-file-access-from-files", "`"--screenshot=$png`"", "`"$url`"")
    $p = Start-Process -FilePath $chrome -ArgumentList $cargs -Wait -PassThru -WindowStyle Hidden
    if (Test-Path $png) { "$n.png -> $([math]::Round((Get-Item $png).Length / 1KB)) KB" } else { "$n.png FAILED (exit $($p.ExitCode))" }
}
Remove-Item $profile -Recurse -Force -ErrorAction SilentlyContinue
