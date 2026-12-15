$ErrorActionPreference = 'Stop'
$src = 'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-155\input\materials\QZKHW-GL-512 微电源模块供货版本和ZZKK出具原则管理办法 A.0 2024.11.07.pdf'
$pdf = Join-Path $env:TEMP 'zk155_src.pdf'
Copy-Item -LiteralPath $src -Destination $pdf -Force
$outDir = 'D:\project\benchmark测试\执行\WorkBuddy\WB-DeepSeek-V41Flash-Later01-20261209\20261209-183334-69f85da6\ZK-155\logs\pages'
if (-not (Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }

Add-Type -AssemblyName System.Runtime.WindowsRuntime | Out-Null
$asTaskGeneric = ([System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1'
})[0]

function Await($op, $type) {
    $asTask = $asTaskGeneric.MakeGenericMethod($type)
    $t = $asTask.Invoke($null, @($op))
    try { $t.Wait(-1) | Out-Null } catch {
        Write-Output ("INNER: " + $_.Exception.InnerException.Message)
        throw
    }
    $t.Result
}

[Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime] | Out-Null
[Windows.Storage.Streams.DataReader, Windows.Storage.Streams, ContentType = WindowsRuntime] | Out-Null
[Windows.Data.Pdf.PdfPageRenderOptions, Windows.Data.Pdf, ContentType = WindowsRuntime] | Out-Null

$sf = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync($pdf)) ([Windows.Storage.StorageFile])
Write-Output ("FILE OK " + $sf.Name)
$doc = Await ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($sf)) ([Windows.Data.Pdf.PdfDocument])
Write-Output ("PAGECOUNT=" + $doc.PageCount)

for ($i = 0; $i -lt $doc.PageCount; $i++) {
    $page = $doc.GetPage($i)
    $stream = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
    $opt = New-Object Windows.Data.Pdf.PdfPageRenderOptions
    $opt.DestinationWidth = [uint32]([math]::Round($page.Size.Width * 2.2))
    $opt.DestinationHeight = [uint32]([math]::Round($page.Size.Height * 2.2))
    $op = $page.RenderToStreamAsync($stream, $opt)
    $task = [System.WindowsRuntimeSystemExtensions]::AsTask($op)
    $task.Wait(-1) | Out-Null
    $stream.Seek(0)
    $size = [int]$stream.Size
    $bytes = New-Object byte[] $size
    $reader = New-Object Windows.Storage.Streams.DataReader($stream)
    $loadOp = $reader.LoadAsync([uint32]$size)
    $loadTask = [System.WindowsRuntimeSystemExtensions]::AsTask($loadOp)
    $loadTask.Wait(-1) | Out-Null
    $reader.ReadBytes($bytes)
    $path = Join-Path $outDir ("page-{0:D2}.png" -f ($i + 1))
    [System.IO.File]::WriteAllBytes($path, $bytes)
    Write-Output ("WROTE " + $path + " bytes=" + $size)
    $reader.Dispose(); $stream.Dispose(); $page.Close()
}
