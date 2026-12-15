param([Parameter(Mandatory)][string]$Jsx, [switch]$Code)
# Runs ExtendScript in the running Photoshop via COM (no plugin). -Jsx <file.jsx> or -Code -Jsx "<js>"
$ErrorActionPreference = 'Stop'
$src = if ($Code) { $Jsx } else { Get-Content -Raw -Encoding UTF8 $Jsx }
$wrapped = "try{ (function(){ $src })() }catch(e){ 'JSX_ERROR: '+e.message+' (line '+e.line+')' }"
$ps = New-Object -ComObject Photoshop.Application
$r = $ps.DoJavaScript($wrapped)
Write-Output $r
if ("$r" -like 'JSX_ERROR:*') { exit 1 }
