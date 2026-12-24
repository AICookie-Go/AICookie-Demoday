# Windows PowerShell 5.1+ or PowerShell 7. No installer or policy changes.
$arch = $env:PROCESSOR_ARCHITECTURE
if ($env:PROCESSOR_ARCHITEW6432) { $arch = $env:PROCESSOR_ARCHITEW6432 }
[Console]::Error.WriteLine("Host: $env:OS $arch (PowerShell $($PSVersionTable.PSVersion))")
$doctor = Join-Path $PSScriptRoot 'creator.py'
foreach ($name in 'py.exe', 'python.exe', 'python3.exe') {
    foreach ($candidate in (Get-Command $name -CommandType Application -All -ErrorAction SilentlyContinue)) {
        $python = $candidate.Path
        # Avoid triggering Microsoft's Store aliases while looking for a real interpreter.
        if ($python -match '\\Microsoft\\WindowsApps\\python3?\.exe$') { continue }
        $prefix = @()
        if ($name -eq 'py.exe') {
            # List installed runtimes before asking the launcher to start Python.
            $versions = & $python -0p 2>&1
            if ($LASTEXITCODE -ne 0 -or "$versions" -notmatch '3\.[0-9]+') { continue }
            $prefix = @('-3')
        }
        & $python @prefix -I -c 'import sys; sys.exit(sys.version_info < (3, 9))' 2>$null
        if ($LASTEXITCODE -eq 0) {
            & $python @prefix -I -X utf8 $doctor doctor
            exit $LASTEXITCODE
        }
    }
}
[Console]::Error.WriteLine('No usable Python 3.9+ found. Check PATH and installed versions. See docs/development/engineering/environment-setup.md')
exit 2
