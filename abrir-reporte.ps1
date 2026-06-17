Set-Location $PSScriptRoot

$env:JAVA_HOME = "C:\Program Files\Java\jdk-21"
$env:PATH      = "C:\Program Files\Java\jdk-21\bin;" + $env:PATH

$allure = "$PSScriptRoot\allure-cli\allure-2.32.0\bin\allure.bat"

Write-Host "Iniciando Allure Report..."
& $allure serve allure-results
