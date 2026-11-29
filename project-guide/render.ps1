$B=$PSScriptRoot
New-Item -ItemType Directory -Force "$B\pages" | Out-Null
Add-Type -AssemblyName System.Runtime.WindowsRuntime
Add-Type -AssemblyName System.Drawing
$null=[Windows.Data.Pdf.PdfDocument,Windows.Data.Pdf,ContentType=WindowsRuntime]
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null=[Windows.Storage.Streams.InMemoryRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$m=[System.WindowsRuntimeSystemExtensions].GetMethods()
$asTask=($m | ?{ $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
$asAct=($m | ?{ $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction' })[0]
function Wait-Op($op,$type){ $t=$asTask.MakeGenericMethod($type).Invoke($null,@($op)); $t.Wait(); $t.Result }
$file=Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync("$B\Project_Guide.pdf")) ([Windows.Storage.StorageFile])
$pdf=Wait-Op ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])
Get-ChildItem "$B\pages\*.png" | Remove-Item
$imgs=@()
for($i=0;$i -lt $pdf.PageCount;$i++){
  $page=$pdf.GetPage($i)
  $ms=New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
  $opt=New-Object Windows.Data.Pdf.PdfPageRenderOptions
  $opt.DestinationWidth=700
  $a=$asAct.Invoke($null,@($page.RenderToStreamAsync($ms,$opt))); $a.Wait()
  $net=[System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($ms.GetInputStreamAt(0))
  $out="$B\pages\p{0:D2}.png" -f ($i+1)
  $fs=[IO.File]::Create($out); $net.CopyTo($fs); $fs.Close(); $page.Dispose(); $imgs+=$out
}
# contact sheets, 4 pages side by side
for($s=0;$s -lt $imgs.Count;$s+=4){
  $bmp=New-Object System.Drawing.Bitmap 2830,990
  $g=[System.Drawing.Graphics]::FromImage($bmp); $g.Clear([System.Drawing.Color]::DimGray)
  for($k=0;$k -lt 4 -and ($s+$k) -lt $imgs.Count;$k++){ $im=[System.Drawing.Image]::FromFile($imgs[$s+$k]); $g.DrawImage($im,$k*710,0,700,990); $im.Dispose() }
  $g.Dispose(); $bmp.Save(("$B\pages\sheet{0:D2}.png" -f ($s/4+1)),[System.Drawing.Imaging.ImageFormat]::Png); $bmp.Dispose()
}
"pages: $($pdf.PageCount)"
