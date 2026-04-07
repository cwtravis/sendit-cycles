@echo off
REM SendIt Cycles - Quick Start Script for Windows

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                   SendIt Cycles - Setup Script                ║
echo ║              Building your e-commerce platform...              ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if Docker is installed
where docker >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed. Please install Docker first.
    echo    Visit: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

where docker-compose >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker Compose is not installed.
    pause
    exit /b 1
)

echo ✅ Docker found
echo ✅ Docker Compose found
echo.

REM Check if docker-compose.yml exists
if not exist "docker-compose.yml" (
    echo ❌ docker-compose.yml not found!
    echo    Please run this script from the project root directory.
    pause
    exit /b 1
)

echo ═══════════════════════════════════════════════════════════════
echo 🚀 Starting SendIt Cycles...
echo ═══════════════════════════════════════════════════════════════
echo.

REM Pull latest images
echo 📦 Downloading Docker images...
docker-compose pull

REM Build and start containers
echo.
echo 🔨 Building containers (this may take 2-3 minutes)...
docker-compose up --build -d

REM Wait for services to start
echo.
echo ⏳ Waiting for services to initialize...
timeout /t 10 /nobreak

echo.
echo ═══════════════════════════════════════════════════════════════
echo 🎉 SendIt Cycles is starting!
echo ═══════════════════════════════════════════════════════════════
echo.
echo 📱 Access the application:
echo.
echo    🌐 Frontend:  http://localhost:3000
echo    🔌 API:       http://localhost:5000/api
echo    ⚙️  Admin:     http://localhost:3000/admin
echo.
echo 🔐 Admin Credentials:
echo.
echo    📧 Email:    admin@senditcycles.com
echo    🔑 Password: admin123
echo.
echo ═══════════════════════════════════════════════════════════════
echo.
echo 💡 Useful commands:
echo.
echo    View logs:       docker-compose logs -f
echo    Stop services:   docker-compose down
echo    Restart:         docker-compose up -d
echo    Database shell:  docker-compose exec db psql -U sendit -d senditcycles
echo.
echo 📚 Documentation:
echo.
echo    Quick Start:     type GETTING_STARTED.md
echo    Full Guide:      type DEPLOYMENT.md
echo    API Reference:   type API_DOCUMENTATION.md
echo    Quick Commands:  type QUICK_REFERENCE.md
echo.
echo ═══════════════════════════════════════════════════════════════
echo.
echo 📊 Service Status:
echo.
docker-compose ps
echo.
echo Ready to send it! 🚴
echo.
pause
