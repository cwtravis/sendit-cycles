# SendIt Cycles

A modern, full-stack e-commerce platform for mountain bikes built with React, Node.js, and Docker.

## Quick Start

```bash
# Clone & run
git clone https://github.com/virtualmonster/senditcycles.git
cd senditcycles

# Demo variant (SQLite, lightweight)
docker-compose -f docker-compose.demo.yml up --build

# Or production variant (PostgreSQL)
docker-compose up --build
```

Access the app at **http://localhost:3000**
- Demo account: `admin@senditcycles.com` / `admin123`

## What's Inside

**Frontend** - React 18 + Vite + Tailwind CSS
- 5 bike categories with product catalog
- Shopping cart & checkout flow
- User authentication
- Admin console for product management

**Backend** - Node.js + Express
- RESTful API with JWT auth
- SQLite (demo) or PostgreSQL (production)
- Order management & processing
- Role-based access control

**Containerized** - Ready to deploy
- `docker-compose.demo.yml` - 150MB footprint (SQLite)
- `docker-compose.yml` - Production variant (PostgreSQL)

## Local Development (without Docker)

**Backend:**
```bash
cd server
npm install
npm run dev  # runs on http://localhost:5000
```

**Frontend:**
```bash
cd client
npm install
npm run dev  # runs on http://localhost:5173
```

## Environment Variables

Create a `.env` file in the `server/` directory:

```env
# Database (uses SQLite by default for demo)
USE_SQLITE=true
SQLITE_PATH=/data/senditcycles.db

# Or use PostgreSQL:
# USE_SQLITE=false
# DB_HOST=localhost
# DB_PORT=5432
# DB_USER=sendit
# DB_PASSWORD=sendit123
# DB_NAME=senditcycles

# Auth
JWT_SECRET=change-this-in-production
JWT_EXPIRES_IN=24h

# Server
PORT=5000
NODE_ENV=development
```

## Key Features

✅ **E-Commerce**
- 5 bike categories (XC, Trail, Downcountry, Enduro, Downhill)
- 8+ product offerings with frame sizes (S/M/L/XL)
- Shopping cart & secure checkout
- Stock management & order processing

✅ **User Accounts**
- Registration & login with JWT auth
- Order history tracking
- Role-based access (user/admin)

✅ **Admin Console**
- Product CRUD operations
- Category management
- Price & stock updates
- Order management

## API Endpoints

**Auth:**
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login & get JWT token
- `GET /api/auth/profile` - Get user profile

**Products:**
- `GET /api/products` - List all products
- `GET /api/products/:id` - Product details
- `GET /api/categories` - List categories
- `GET /api/categories/:id/products` - Products by category

**Orders:**
- `POST /api/orders` - Create order
- `GET /api/orders` - User's orders
- `GET /api/orders/:id` - Order details

**Admin:**
- `GET/POST/PUT/DELETE /api/admin/products` - Product management
- `GET/POST/PUT/DELETE /api/admin/categories` - Category management

See [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for complete endpoint reference.

## Architecture

[ARCHITECTURE.md](ARCHITECTURE.md) contains detailed technical architecture, database schema, and deployment patterns.

## License

MIT

- **Containerization**: Docker & Docker Compose

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for local development)

### Run with Docker

```bash
docker-compose up
```

Access:
- Frontend: http://localhost:3000
- API: http://localhost:5000
- Admin: http://localhost:3000/admin

### Local Development

**Backend:**
```bash
cd server
npm install
npm run dev
```

**Frontend:**
```bash
cd client
npm install
npm run dev
```

## Project Structure

```
senditcycles/
├── server/               # Express backend API
│   ├── src/
│   │   ├── routes/      # API endpoints
│   │   ├── middleware/  # Auth, validation, etc.
│   │   ├── models/      # Database models
│   │   └── index.js     # Server entry
│   └── database/        # SQL migrations
├── client/              # React frontend
│   ├── src/
│   │   ├── pages/       # Page components
│   │   ├── components/  # Reusable components
│   │   ├── store/       # State management
│   │   └── App.jsx      # Main app
│   └── vite.config.js
├── docker-compose.yml
└── .env.example
