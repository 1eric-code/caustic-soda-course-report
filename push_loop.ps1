# 分块增量推送循环：6个提交组，每组提交后带探测重试地推送
$ErrorActionPreference = "Continue"
$git = "C:\Program Files\Git\cmd\git.exe"
Set-Location "C:\Users\18397\AppData\Roaming\tokenworks-desktop-harness\imported-workspaces\27b734eb498dc6a6"

$groups = @(
  @{ Msg = "初始提交 1/6：烧碱工艺汇报核心文档（三册MD/DOCX/PDF、构建脚本、GB标准备查件）"; Add = @(".gitignore", "烧碱*.md", "烧碱*.docx", "烧碱*.pdf", "build_docx.py", "gb21257-2024.pdf") },
  @{ Msg = "初始提交 2/6：source 课程课件与文本（CTHM7101）"; Add = @("source") },
  @{ Msg = "初始提交 3/6：anode_work 图片资产（figs）"; Add = @("anode_work/figs") },
  @{ Msg = "初始提交 4/6：anode_work 交付物（deliverables）"; Add = @("anode_work/deliverables") },
  @{ Msg = "初始提交 5/6：anode_work 脚本与杂项"; Add = @("anode_work") },
  @{ Msg = "初始提交 6/6：work/docx_build/crops/批改参考及根目录文件"; Add = @("-A") }
)

function Test-GH {
  try {
    $r = Invoke-WebRequest -Uri "https://github.com" -Method Head -TimeoutSec 12 -UseBasicParsing
    return ($r.StatusCode -eq 200)
  } catch { return $false }
}

$first = $true
foreach ($g in $groups) {
  Write-Output ("=== GROUP: " + $g.Msg)
  if ($g.Add[0] -eq "-A") {
    & $git add -A 2>&1 | Out-Null
  } else {
    foreach ($p in $g.Add) { & $git add -- $p 2>&1 | Out-Null }
  }
  & $git commit -q -m $g.Msg 2>&1 | Out-Null
  $hash = (& $git rev-parse --short HEAD) 2>&1
  Write-Output ("committed: " + $hash)
  $pushed = $false
  for ($t = 1; $t -le 10; $t++) {
    if (-not (Test-GH)) {
      Write-Output ("try {0}: github不可达，90秒后重试" -f $t)
      Start-Sleep -Seconds 90
      continue
    }
    if ($first) { $out = & $git push -u origin newmain:main 2>&1 | Out-String }
    else { $out = & $git push origin newmain:main 2>&1 | Out-String }
    if ($LASTEXITCODE -eq 0) {
      Write-Output ("PUSH OK (try {0}): {1}" -f $t, $hash)
      $pushed = $true
      $first = $false
      break
    }
    $line = (($out -split "`n") | Where-Object { $_ -match "error|fatal|rejected|reset" } | Select-Object -First 1)
    Write-Output ("try {0} push失败: {1}" -f $t, $line)
    Start-Sleep -Seconds 90
  }
  if (-not $pushed) {
    Write-Output ("GROUP_PUSH_FAILED: " + $g.Msg)
    exit 1
  }
}
& $git branch -D main 2>&1 | Out-Null
& $git branch -m newmain main 2>&1 | Out-Null
Write-Output "ALL_PUSHED_AND_RENAMED"
& $git log --oneline 2>&1 | Out-String
& $git status -sb 2>&1 | Out-String