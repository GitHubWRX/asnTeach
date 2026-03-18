# Pre-commit check script for ASN.1 Teaching Tool
# Run before committing to ensure code passes CI

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "ASN.1 Tool - Pre-commit Check" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$ErrorCount = 0

# Check 1: Python version
Write-Host "1. Check Python version..." -ForegroundColor Yellow
$pythonVersion = py --version 2>&1
Write-Host "   $pythonVersion" -ForegroundColor Gray

# Check 2: Run unit tests
Write-Host ""
Write-Host "2. Run unit tests..." -ForegroundColor Yellow
try {
    $testOutput = py -m unittest tests.test_asn1 -v 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   PASS: Tests passed" -ForegroundColor Green
        $testOutput | Select-String "Ran .* tests" | ForEach-Object {
            Write-Host "   $_" -ForegroundColor Gray
        }
    } else {
        Write-Host "   FAIL: Tests failed" -ForegroundColor Red
        Write-Host $testOutput -ForegroundColor Red
        $ErrorCount++
    }
} catch {
    Write-Host "   FAIL: Test execution error: $_" -ForegroundColor Red
    $ErrorCount++
}

# Check 3: Run example code
Write-Host ""
Write-Host "3. Run example code..." -ForegroundColor Yellow

$examples = @(
    "examples/basic_encode.py",
    "examples/3gpp_demo.py",
    "examples/quiz_demo.py"
)

foreach ($example in $examples) {
    Write-Host "   Running $example..." -ForegroundColor Gray
    try {
        $output = py $example 2>&1
        if ($LASTEXITCODE -ne 0) {
            Write-Host "   FAIL: $example failed" -ForegroundColor Red
            $ErrorCount++
        }
    } catch {
        Write-Host "   FAIL: $example error: $_" -ForegroundColor Red
        $ErrorCount++
    }
}

if ($ErrorCount -eq 0) {
    Write-Host "   PASS: All examples run successfully" -ForegroundColor Green
}

# Check 4: Verify main program
Write-Host ""
Write-Host "4. Verify main program..." -ForegroundColor Yellow
try {
    $mainOutput = py main.py --demo 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   PASS: Main program works" -ForegroundColor Green
    } else {
        Write-Host "   FAIL: Main program execution failed" -ForegroundColor Red
        $ErrorCount++
    }
} catch {
    Write-Host "   FAIL: Main program error: $_" -ForegroundColor Red
    $ErrorCount++
}

# Check 5: Code style check (if flake8 installed)
Write-Host ""
Write-Host "5. Check code style..." -ForegroundColor Yellow
try {
    $flake8Check = py -m flake8 --version 2>&1
    Write-Host "   flake8 installed, running check..." -ForegroundColor Gray
    
    $flake8Output = py -m flake8 src/ tests/ --max-line-length=100 --ignore=E501,W503 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "   PASS: Code style check passed" -ForegroundColor Green
    } else {
        Write-Host "   WARN: Code style issues found (warning only)" -ForegroundColor Yellow
        Write-Host $flake8Output -ForegroundColor Gray
    }
} catch {
    Write-Host "   INFO: flake8 not installed, skipping style check" -ForegroundColor Gray
    Write-Host "   Tip: pip install flake8" -ForegroundColor Gray
}

# Summary
Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

if ($ErrorCount -eq 0) {
    Write-Host "PASS: All checks passed! Safe to commit." -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "  git add ." -ForegroundColor Gray
    Write-Host "  git commit -m 'your message'" -ForegroundColor Gray
    exit 0
} else {
    Write-Host "FAIL: Found $ErrorCount errors. Please fix before committing." -ForegroundColor Red
    Write-Host ""
    Write-Host "Suggestions:" -ForegroundColor Yellow
    Write-Host "  1. Check error messages above" -ForegroundColor Gray
    Write-Host "  2. Fix the issues" -ForegroundColor Gray
    Write-Host "  3. Re-run this script" -ForegroundColor Gray
    exit 1
}
