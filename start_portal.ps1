# It's Exam Babe — Start both Django API (8000) and React Vite frontend (5173)
$root = Split-Path -Parent $MyInvocation.MyCommand.Path

Write-Host "Starting Django REST Framework Backend on http://127.0.0.1:8000 ..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$root\backend'; .\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8000"

Start-Sleep -Seconds 2

Write-Host "Starting React (Vite) Frontend on http://localhost:5173 ..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Set-Location '$root\frontend'; npm run dev"

Write-Host "`nPortal launched! Open http://localhost:5173 in your browser." -ForegroundColor Cyan
Write-Host "Optional: Add GEMINI_API_KEY in backend\.env to enable live Google Gemini AI." -ForegroundColor Gray
Write-Host "`n`"with love GNITC ❤️ CSE Student`"" -ForegroundColor Magenta
