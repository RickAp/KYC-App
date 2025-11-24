@echo off
echo === KYC Verification System Setup ===
echo.

if not exist .env (
    echo Creating .env file from example...
    copy env.example .env
    echo [OK] .env file created
    echo.
    echo [WARNING] IMPORTANT: Edit .env and add your MongoDB Atlas URI
    echo.
) else (
    echo [OK] .env file already exists
)

echo Starting Docker containers...
docker-compose up --build -d

echo.
echo Waiting for services to be ready...
timeout /t 10 /nobreak >nul

echo.
echo Loading sample data...
docker-compose exec -T backend python seed_data.py

echo.
echo === Setup Complete! ===
echo.
echo Frontend: http://localhost:3000
echo Backend:  http://localhost:8000
echo API Docs: http://localhost:8000/docs
echo.
pause

