#!/bin/bash
# SendIt Cycles - Quick Start Script

echo "╔════════════════════════════════════════════════════════════════╗"
echo "║                   SendIt Cycles - Setup Script                ║"
echo "║              Building your e-commerce platform...              ║"
echo "╚════════════════════════════════════════════════════════════════╝"
echo ""

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    echo "   Visit: https://www.docker.com/products/docker-desktop"
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed."
    exit 1
fi

echo "✅ Docker found"
echo "✅ Docker Compose found"
echo ""

# Check if we're in the right directory
if [ ! -f "docker-compose.yml" ]; then
    echo "❌ docker-compose.yml not found!"
    echo "   Please run this script from the project root directory."
    exit 1
fi

echo "═══════════════════════════════════════════════════════════════"
echo "🚀 Starting SendIt Cycles..."
echo "═══════════════════════════════════════════════════════════════"
echo ""

# Pull latest images
echo "📦 Downloading Docker images..."
docker-compose pull

# Build and start containers
echo ""
echo "🔨 Building containers (this may take 2-3 minutes)..."
docker-compose up --build -d

# Wait for database to be ready
echo ""
echo "⏳ Waiting for database to initialize..."
sleep 10

# Check if services are running
echo ""
echo "✅ Checking services..."

if docker-compose ps | grep -q "senditcycles_db.*healthy"; then
    echo "✅ Database is ready"
else
    echo "⚠️  Database initializing... (may take a moment)"
fi

sleep 5

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo "🎉 SendIt Cycles is starting!"
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "📱 Access the application:"
echo ""
echo "   🌐 Frontend:  http://localhost:3000"
echo "   🔌 API:       http://localhost:5000/api"
echo "   ⚙️  Admin:     http://localhost:3000/admin"
echo ""
echo "🔐 Admin Credentials:"
echo ""
echo "   📧 Email:    admin@senditcycles.com"
echo "   🔑 Password: admin123"
echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "💡 Useful commands:"
echo ""
echo "   View logs:       docker-compose logs -f"
echo "   Stop services:   docker-compose down"
echo "   Restart:         docker-compose up -d"
echo "   Database shell:  docker-compose exec db psql -U sendit -d senditcycles"
echo ""
echo "📚 Documentation:"
echo ""
echo "   Quick Start:     cat GETTING_STARTED.md"
echo "   Full Guide:      cat DEPLOYMENT.md"
echo "   API Reference:   cat API_DOCUMENTATION.md"
echo "   Quick Commands:  cat QUICK_REFERENCE.md"
echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""

# Show container status
echo "📊 Service Status:"
echo ""
docker-compose ps

echo ""
echo "Ready to send it! 🚴‍♂️"
