# check.ps1: the ONE command that runs every check for this project.
# Agents run this instead of assembling commands. Run it in the Python environment that has pytest and the app's dependencies.
# Each step below is a command written in README.md (Tests section).
Set-Location $PSScriptRoot
$ErrorActionPreference = "Continue"
$script:failed = $false

function Step([string]$Name, [scriptblock]$Cmd) {
  Write-Host "== $Name"
  $global:LASTEXITCODE = 0
  & $Cmd
  if ($LASTEXITCODE -ne 0) { Write-Host "FAILED: $Name"; $script:failed = $true }
}

Step "offline tests" { python -m pytest tests/test_math_input.py tests/test_inference_parsing.py tests/test_inference_errors.py tests/test_inference_request.py tests/test_language_detect.py tests/test_no_localhost.py -q }

if ($script:failed) { Write-Host "CHECKS FAILED"; exit 1 }
Write-Host "ALL CHECKS PASSED"
