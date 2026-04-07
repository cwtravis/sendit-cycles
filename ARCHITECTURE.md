# SendIt Cycles - Architecture Diagram

## System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CLIENT BROWSER                                │
│                       http://localhost:3000                             │
└──────────────────────────────────┬──────────────────────────────────────┘
                                   │
                          HTTP/HTTPS Traffic
                                   │
        ┌──────────────────────────┼──────────────────────────┐
        │                          │                          │
┌───────▼────────────┐  ┌──────────▼──────────┐  ┌───────────▼────────┐
│  FRONTEND LAYER    │  │  ADMIN CONSOLE     │  │  STATIC ASSETS     │
│  (React + Vite)    │  │  (React + Vite)    │  │  (CSS, Images)     │
│                    │  │                    │  │                    │
│ • Shop page        │  │ • Product CRUD     │  │ • Tailwind CSS     │
│ • Cart page        │  │ • Category CRUD    │  │ • App logo         │
│ • Auth pages       │  │ • Inventory mgmt   │  │ • Product images   │
│ • Order history    │  │ • Price updates    │  │                    │
└────────┬───────────┘  └────────┬───────────┘  └────────┬───────────┘
         │                       │                       │
         │          All served by NGINX                  │
         │          (Single entry point)                 │
         │                                               │
         └───────────────────┬───────────────────────────┘
                             │
                  NGINX Reverse Proxy
                  Port: 80 (inside) / 3000 (external)
                             │
         ┌───────────────────┴───────────────────┐
         │                                       │
    REST API Calls                       Static Assets
    (JSON over HTTP)                     (Built React app)
         │                                       │
    ┌────▼──────────────────────────────────────▼────┐
    │            API ROUTING LAYER (NGINX)           │
    │  • /api/*  → Backend service                   │
    │  • /*      → Frontend static files             │
    └────┬──────────────────────────────────────────┐
         │
         │ Internal Docker Network
         │
    ┌────▼─────────────────────────────────────────┐
    │        BACKEND API SERVICE                   │
    │     (Node.js + Express)                      │
    │     Port: 5000 (internal only)               │
    │                                              │
    │  Routes:                                     │
    │  ├─ POST   /api/auth/register               │
    │  ├─ POST   /api/auth/login                  │
    │  ├─ GET    /api/auth/profile (protected)    │
    │  ├─ GET    /api/products                    │
    │  ├─ POST   /api/orders (protected)          │
    │  ├─ GET    /api/orders (protected)          │
    │  ├─ POST   /api/admin/products (admin)      │
    │  ├─ PUT    /api/admin/products/:id (admin)  │
    │  ├─ DELETE /api/admin/products/:id (admin)  │
    │  ├─ POST   /api/admin/categories (admin)    │
    │  └─ ...                                     │
    │                                              │
    │  Middleware:                                 │
    │  ├─ JWT Authentication                      │
    │  ├─ Role-based Access Control               │
    │  ├─ Input Validation                        │
    │  └─ Error Handling                          │
    │                                              │
    │  Database Connection (via pg library)        │
    └────┬────────────────────────────────────────┘
         │
         │ Connection Pooling
         │ (pg.Pool)
         │
    ┌────▼─────────────────────────────────────────┐
    │     DATABASE SERVICE                         │
    │     (PostgreSQL 15 Alpine)                   │
    │     Port: 5432 (internal only)               │
    │                                              │
    │  Tables:                                     │
    │  ├─ users (id, email, password, role...)    │
    │  ├─ categories (id, name, description)      │
    │  ├─ products (id, category_id, name,        │
    │  │             price, stock, image...)      │
    │  ├─ orders (id, user_id, total, status...)  │
    │  └─ order_items (id, order_id, product_id) │
    │                                              │
    │  Indexes:                                    │
    │  ├─ products(category_id)                   │
    │  ├─ orders(user_id)                         │
    │  ├─ users(email) UNIQUE                     │
    │  └─ ...                                     │
    │                                              │
    │  Features:                                   │
    │  ├─ ACID Transactions                       │
    │  ├─ Automatic Timestamps                    │
    │  ├─ Foreign Key Constraints                 │
    │  └─ Connection Pooling (25 connections)     │
    └────────────────────────────────────────────┘


Persistent Storage:
└─ PostgreSQL Data Volume: postgres_data (docker volume)
```

---

## Container Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        DOCKER COMPOSE                                   │
│                      (3 Service Network)                                │
└─────────────────────────────────────────────────────────────────────────┘
        │                       │                       │
        │                       │                       │
  ┌─────▼─────┐         ┌───────▼────┐         ┌───────▼────┐
  │  CLIENT    │         │  SERVER    │         │     DB     │
  │ Container  │         │ Container  │         │ Container  │
  ├────────────┤         ├────────────┤         ├────────────┤
  │ Image:     │         │ Image:     │         │ Image:     │
  │ node:18 +  │         │ node:18 +  │         │ postgres   │
  │ vite build │         │ express    │         │ :15-alpine │
  │ + nginx    │         │            │         │            │
  ├────────────┤         ├────────────┤         ├────────────┤
  │ Port: 80   │         │ Port: 5000 │         │ Port: 5432 │
  │ (internal) │         │ (internal) │         │ (internal) │
  │ :3000 ext  │         │ :5000 ext  │         │            │
  ├────────────┤         ├────────────┤         ├────────────┤
  │ Size: ~45  │         │ Size: ~150 │         │ Size: ~80  │
  │ MB         │         │ MB         │         │ MB         │
  ├────────────┤         ├────────────┤         ├────────────┤
  │ Services:  │         │ Services:  │         │ Services:  │
  │ • Nginx    │         │ • Node.js  │         │ • PG       │
  │ • React    │         │ • Express  │         │ • Health   │
  │   (static) │         │ • API      │         │   checks   │
  │ • Live app │         │            │         │            │
  └────┬───────┘         └────┬───────┘         └────┬───────┘
       │                      │                      │
       └──────────┬───────────┴──────────┬───────────┘
                  │                      │
           ┌──────▼──────┐        ┌──────▼──────┐
           │   Internal  │        │   Persistent│
           │   Network   │        │   Volume    │
           │  (sendit    │        │ (postgres   │
           │  cycles_    │        │ _data)      │
           │ network)    │        │             │
           └─────────────┘        └─────────────┘
```

---

## Data Flow Diagram

```
USER ACTION                          SYSTEM RESPONSE

1. REGISTER / LOGIN
┌──────────────┐
│ User enters  │
│ email &      │      HTTP POST
│ password     │────────────────┐
└──────────────┘                │
                            ┌───▼────────┐
                            │ Validation  │
                            │ & Hashing   │
                            └───┬────────┘
                                │
                          ┌─────▼──────────┐
                          │ INSERT into    │
                          │ users table    │
                          │ (bcryptjs)     │
                          └─────┬──────────┘
                                │
                          ┌─────▼──────────┐
                          │ Generate JWT   │
                          │ token          │
                          └─────┬──────────┘
                                │
                     ┌──────────▼──────────┐
                     │ Return token +      │
                     │ user data to client │
                     └────────────────────┘


2. BROWSE PRODUCTS
┌──────────────┐
│ User visits  │
│ /shop page   │      HTTP GET
│              │────────────────┐
└──────────────┘                │
                     ┌──────────▼─────────┐
                     │ Get products &     │
                     │ categories from DB │
                     └──────────┬─────────┘
                                │
                          ┌─────▼──────────┐
                          │ Query with     │
                          │ indexes for    │
                          │ fast lookup    │
                          └─────┬──────────┘
                                │
                     ┌──────────▼──────────┐
                     │ Return JSON with   │
                     │ 8 sample bikes     │
                     │ & 5 categories     │
                     └────────────────────┘


3. ADD TO CART & CHECKOUT
┌──────────────┐
│ User clicks  │
│ "Add to Cart"│      Local Cart State Update (React)
│              │──────────────────┐
└──────────────┘                  │
                          ┌───────▼──────────┐
                          │ useCart hook     │
                          │ updates state    │
                          └───────┬──────────┘
                                  │
                     ┌────────────▼─────────┐
                     │ User clicks checkout │
                     │ (after login)        │
                     └────────────┬─────────┘
                                  │
                            HTTP POST
                            with JWT token
                                  │
                     ┌────────────▼──────────────┐
                     │ Backend validates:        │
                     │ • User authentication     │
                     │ • Product exists          │
                     │ • Stock available         │
                     └────────────┬──────────────┘
                                  │
                          ┌───────▼───────────┐
                          │ Database          │
                          │ TRANSACTION:      │
                          │ 1. Create order   │
                          │ 2. Add items      │
                          │ 3. Update stock   │
                          │ COMMIT or ROLLBACK│
                          └───────┬───────────┘
                                  │
                     ┌────────────▼──────────┐
                     │ Return order ID to   │
                     │ client               │
                     └────────────┬─────────┘
                                  │
                     ┌────────────▼──────────┐
                     │ Show success message │
                     │ Redirect to /orders  │
                     └──────────────────────┘


4. ADMIN EDIT PRODUCT
┌──────────────────┐
│ Admin clicks     │
│ "Edit" on bike   │     HTTP PUT
│ in /admin panel  │────────────────┐
└──────────────────┘                │
                       ┌────────────▼──────────┐
                       │ Verify JWT token     │
                       │ Verify admin role    │
                       └────────────┬─────────┘
                                    │
                       ┌────────────▼──────────┐
                       │ Validate input data  │
                       │ (price, stock, name) │
                       └────────────┬─────────┘
                                    │
                       ┌────────────▼──────────┐
                       │ UPDATE products      │
                       │ table with new data  │
                       │ auto timestamp       │
                       └────────────┬─────────┘
                                    │
                       ┌────────────▼──────────┐
                       │ Return updated       │
                       │ product to admin UI  │
                       └────────────┬─────────┘
                                    │
                       ┌────────────▼──────────┐
                       │ Show success toast   │
                       │ Update product list  │
                       └──────────────────────┘
```

---

## Request/Response Cycle Example

```
CLIENT REQUEST (Login)
┌─────────────────────────────────────────┐
│ POST http://localhost:3000/api/auth/    │
│ Body: {                                  │
│   "email": "admin@senditcycles.com",    │
│   "password": "admin123"                │
│ }                                        │
└─────────────────────────────────────────┘
              │ HTTP Request
              ▼
        ┌─────────────┐
        │ NGINX Proxy │
        │ Port 3000   │
        └─────────────┘
              │
              ▼
        ┌─────────────────┐
        │ Route to Backend│
        │ :5000/api/...   │
        └─────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Express Middleware   │
        │ • Body parser        │
        │ • CORS               │
        │ • Error handler      │
        └──────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Route Handler        │
        │ POST /auth/login     │
        └──────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Validate input       │
        │ • Email required?    │
        │ • Password required? │
        └──────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Query database       │
        │ SELECT * FROM users  │
        │ WHERE email = $1     │
        └──────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Compare passwords    │
        │ bcrypt.compare()     │
        └──────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Generate JWT token   │
        │ 7 day expiry         │
        └──────────────────────┘
              │
              ▼
CLIENT RESPONSE (Success)
┌─────────────────────────────────────────┐
│ Status: 200 OK                          │
│ Body: {                                  │
│   "message": "Login successful",        │
│   "user": {                             │
│     "id": 1,                            │
│     "email": "admin@senditcycles.com",  │
│     "first_name": "Admin",              │
│     "last_name": "User",                │
│     "role": "admin"                     │
│   },                                    │
│   "token": "eyJhbGciOiJIUzI1NiIs..."   │
│ }                                        │
└─────────────────────────────────────────┘
              │
              ▼
        ┌──────────────────────┐
        │ Browser receives     │
        │ • Saves token        │
        │ • Saves user info    │
        │ • Redirects to /shop │
        └──────────────────────┘
```

---

## Technology Stack Layers

```
┌──────────────────────────────────────────────────────────────────┐
│ PRESENTATION LAYER                                               │
│ ┌────────────────────────────────────────────────────────────┐   │
│ │ React 18 + React Router v6 + Tailwind CSS                 │   │
│ │ • Component-based architecture                             │   │
│ │ • Hooks for state management                              │   │
│ │ • Responsive mobile-first design                          │   │
│ │ • ~250KB production build (gzipped)                        │   │
│ └────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
                            │
                       AXIOS HTTP
                            │
┌──────────────────────────────────────────────────────────────────┐
│ API LAYER                                                        │
│ ┌────────────────────────────────────────────────────────────┐   │
│ │ Express.js + Node.js                                       │   │
│ │ • RESTful API design                                       │   │
│ │ • JWT authentication                                       │   │
│ │ • Input validation                                         │   │
│ │ • Error handling                                           │   │
│ │ • CORS enabled                                             │   │
│ └────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
                            │
                       pg Library
                            │
┌──────────────────────────────────────────────────────────────────┐
│ DATABASE LAYER                                                   │
│ ┌────────────────────────────────────────────────────────────┐   │
│ │ PostgreSQL 15                                              │   │
│ │ • Relational schema (6 tables)                             │   │
│ │ • ACID compliance                                          │   │
│ │ • Indexes for performance                                  │   │
│ │ • Connection pooling                                       │   │
│ │ • Foreign keys & constraints                              │   │
│ └────────────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────────┘
```

---

## Deployment Architecture (Optional)

For scaling to production:

```
┌─────────────────────────────────────────────────────────────────────┐
│                    LOAD BALANCER (ALB/NLB)                          │
│                      Port 443 (HTTPS)                               │
└────────┬────────────────┬────────────────┬────────────────┬─────────┘
         │                │                │                │
    ┌────▼────┐      ┌────▼────┐     ┌────▼────┐     ┌────▼────┐
    │ Frontend │      │ Frontend │     │ Frontend │     │ Frontend │
    │   Pod    │      │   Pod    │     │   Pod    │     │   Pod    │
    │   #1     │      │   #2     │     │   #3     │     │   #4     │
    └────┬─────┘      └────┬─────┘     └────┬─────┘     └────┬─────┘
         │                │                │                │
         └────────┬───────┴────────────────┴────────────────┘
                  │
            ┌─────▼──────────────┐
            │ Service Mesh       │
            │ (Istio)            │
            └──────────────────────┘
                  │
      ┌──────────┼──────────┐
      │          │          │
   ┌──▼────┐  ┌──▼────┐  ┌──▼────┐
   │Backend│  │Backend│  │Backend│  
   │ Pod   │  │ Pod   │  │ Pod   │
   │ #1    │  │ #2    │  │ #3    │
   └───────┘  └───────┘  └───────┘
       │          │          │
       └──────┬───┴────┬─────┘
         ┌────▼──────┴──┐
         │   RDS Multi- │
         │   AZ DB      │
         │   (Primary)  │
         └─────────────┘
              │
         ┌────▼──────┐
         │   RDS     │
         │ Standby   │
         └───────────┘
```

---

That's your complete SendIt Cycles infrastructure! 🚴‍♂️
