$base = "D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-124358-badffdb7\ZK-092\input\materials"
$outDir = "D:\project\benchmark测试\执行\Pi\Pi-Grok\20261204-124358-badffdb7\ZK-092\logs"
$patterns = "集成电路|直接采购成品|营销中心|南宁|岗位映射|未上线|已上线|销售"
foreach ($fname in @("ZK-018-messages.json","ZK-037-messages.json","ZK-040-messages.json")) {
  $data = Get-Content -LiteralPath (Join-Path $base $fname) -Raw -Encoding UTF8 | ConvertFrom-Json
  $hits = New-Object System.Collections.Generic.List[string]
  $i = 0
  foreach ($m in $data.messages) {
    $i++
    $text = ($m | ConvertTo-Json -Depth 20 -Compress)
    if ($text -match $patterns) {
      $id = $m.message_id; if (-not $id) { $id = $m.id }; if (-not $id) { $id = $m.msg_id }
      $sender = $m.sender; if (-not $sender) { $sender = $m.from }; if (-not $sender) { $sender = $m.user }
      $ts = $m.create_time; if (-not $ts) { $ts = $m.timestamp }; if (-not $ts) { $ts = $m.time }
      $snippet = $text
      if ($snippet.Length -gt 1500) { $snippet = $snippet.Substring(0,1500) }
      $hits.Add(("MSG#$i id=$id sender=$sender ts=$ts`n$snippet`n---"))
    }
  }
  $path = Join-Path $outDir ("hits_" + ($fname -replace '\.json$','.txt'))
  Set-Content -LiteralPath $path -Value ($hits -join "`n") -Encoding UTF8
  Write-Output "$fname hits=$($hits.Count) -> $path"
}
