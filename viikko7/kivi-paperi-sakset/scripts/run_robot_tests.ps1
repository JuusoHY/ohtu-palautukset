$ErrorActionPreference = "Stop"

$projectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$uv = (Get-Command uv -ErrorAction Stop).Source
$robotExitCode = 1
$server = $null
$originalPath = $env:PATH

try {
    $python = (& $uv run python -c "import sys; print(sys.executable)").Trim()
    if ($LASTEXITCODE -ne 0) {
        throw "uv could not locate the project Python interpreter."
    }

    $server = Start-Process `
        -FilePath $python `
        -ArgumentList @("src/web.py") `
        -WorkingDirectory $projectRoot `
        -PassThru `
        -WindowStyle Hidden

    $ready = $false
    $deadline = (Get-Date).AddSeconds(30)
    while ((Get-Date) -lt $deadline) {
        if ($server.HasExited) {
            throw "The web server exited before becoming ready."
        }

        try {
            $response = Invoke-WebRequest `
                -Uri "http://127.0.0.1:5001" `
                -TimeoutSec 2 `
                -UseBasicParsing
            if ($response.StatusCode -eq 200) {
                $ready = $true
                break
            }
        } catch {
            Start-Sleep -Seconds 1
        }
    }

    if (-not $ready) {
        throw "The web server did not become ready at http://127.0.0.1:5001."
    }

    Push-Location $projectRoot
    try {
        $env:PATH = (($env:PATH -split ';' | Where-Object { $_ -notlike '*\WebDriver\bin*' }) -join ';')
        & $uv run robot --outputdir robot-results tests/robot
        $robotExitCode = $LASTEXITCODE
    } finally {
        $env:PATH = $originalPath
        Pop-Location
    }
} catch {
    [Console]::Error.WriteLine($_)
    $robotExitCode = 1
} finally {
    $env:PATH = $originalPath
    if ($null -ne $server -and -not $server.HasExited) {
        Stop-Process -Id $server.Id
    }
}

exit $robotExitCode
