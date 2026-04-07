# SendIt Cycles - API Documentation

## Base URL
`http://localhost:5000/api` (development)

## Authentication
Use JWT tokens in Authorization header:
```
Authorization: Bearer <token>
```

---

## Auth Endpoints

### Register User
```
POST /auth/register

Body:
{
  "email": "user@example.com",
  "password": "secure_password",
  "first_name": "John",
  "last_name": "Doe"
}

Response (201):
{
  "message": "User registered successfully",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "user"
  },
  "token": "eyJhbGciOiJIUzI1NiIs..."
}
```

### Login
```
POST /auth/login

Body:
{
  "email": "user@example.com",
  "password": "secure_password"
}

Response (200):
{
  "message": "Login successful",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "user"
  },
  "token": "eyJhbGciOiJIUzI1NiIs..."
}
```

### Get Profile
```
GET /auth/profile
Authorization: Bearer <token>

Response (200):
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "role": "user",
  "created_at": "2026-02-06T10:30:00Z"
}
```

---

## Product Endpoints (Public)

### Get All Products
```
GET /products

Response (200):
[
  {
    "id": 1,
    "category_id": 1,
    "name": "Swift XC Pro",
    "description": "Lightweight cross-country racer",
    "price": 1499.99,
    "stock_quantity": 15,
    "image_url": "https://...",
    "category_name": "XC",
    "created_at": "2026-02-06T10:30:00Z",
    "updated_at": "2026-02-06T10:30:00Z"
  },
  ...
]
```

### Get Single Product
```
GET /products/:id

Response (200):
{
  "id": 1,
  "category_id": 1,
  "name": "Swift XC Pro",
  "description": "Lightweight cross-country racer",
  "price": 1499.99,
  "stock_quantity": 15,
  "image_url": "https://...",
  "category_name": "XC",
  "created_at": "2026-02-06T10:30:00Z",
  "updated_at": "2026-02-06T10:30:00Z"
}
```

### Get Categories
```
GET /categories

Response (200):
[
  {
    "id": 1,
    "name": "XC",
    "description": "Cross-Country bikes for speed and efficiency",
    "created_at": "2026-02-06T10:30:00Z"
  },
  ...
]
```

### Get Products by Category
```
GET /categories/:categoryId/products

Response (200):
[
  {
    "id": 1,
    "category_id": 1,
    "name": "Swift XC Pro",
    ...
  },
  ...
]
```

---

## Order Endpoints (Authenticated)

### Create Order
```
POST /orders
Authorization: Bearer <token>

Body:
{
  "items": [
    {
      "product_id": 1,
      "quantity": 2
    },
    {
      "product_id": 3,
      "quantity": 1
    }
  ]
}

Response (201):
{
  "id": 1,
  "user_id": 1,
  "total_price": 4699.97,
  "status": "pending",
  "created_at": "2026-02-06T10:30:00Z",
  "updated_at": "2026-02-06T10:30:00Z"
}
```

### Get User's Orders
```
GET /orders
Authorization: Bearer <token>

Response (200):
[
  {
    "id": 1,
    "user_id": 1,
    "total_price": 4699.97,
    "status": "pending",
    "created_at": "2026-02-06T10:30:00Z",
    "updated_at": "2026-02-06T10:30:00Z",
    "items": [
      {
        "product_id": 1,
        "name": "Swift XC Pro",
        "quantity": 2,
        "price": 1499.99
      },
      ...
    ]
  },
  ...
]
```

### Get Single Order
```
GET /orders/:id
Authorization: Bearer <token>

Response (200):
{
  "id": 1,
  "user_id": 1,
  "total_price": 4699.97,
  "status": "pending",
  "created_at": "2026-02-06T10:30:00Z",
  "updated_at": "2026-02-06T10:30:00Z",
  "items": [
    {
      "product_id": 1,
      "name": "Swift XC Pro",
      "quantity": 2,
      "price": 1499.99
    },
    ...
  ]
}
```

---

## Admin Endpoints (Admin Role Required)

### Create Product
```
POST /admin/products
Authorization: Bearer <token>

Body:
{
  "category_id": 1,
  "name": "New Bike",
  "description": "Amazing bike description",
  "price": 2499.99,
  "stock_quantity": 20,
  "image_url": "https://..."
}

Response (201):
{
  "id": 9,
  "category_id": 1,
  "name": "New Bike",
  "description": "Amazing bike description",
  "price": 2499.99,
  "stock_quantity": 20,
  "image_url": "https://...",
  "created_at": "2026-02-06T10:30:00Z",
  "updated_at": "2026-02-06T10:30:00Z"
}
```

### Update Product
```
PUT /admin/products/:id
Authorization: Bearer <token>

Body (all fields optional):
{
  "name": "Updated Name",
  "description": "Updated description",
  "price": 2799.99,
  "stock_quantity": 25,
  "image_url": "https://...",
  "category_id": 2
}

Response (200):
{
  "id": 9,
  "category_id": 2,
  "name": "Updated Name",
  "description": "Updated description",
  "price": 2799.99,
  "stock_quantity": 25,
  "image_url": "https://...",
  "created_at": "2026-02-06T10:30:00Z",
  "updated_at": "2026-02-06T11:45:00Z"
}
```

### Delete Product
```
DELETE /admin/products/:id
Authorization: Bearer <token>

Response (200):
{
  "message": "Product deleted",
  "product": {
    "id": 9,
    "name": "Deleted Bike",
    ...
  }
}
```

### Get Categories (Admin)
```
GET /admin/categories
Authorization: Bearer <token>

Response (200):
[
  {
    "id": 1,
    "name": "XC",
    "description": "Cross-Country bikes...",
    "created_at": "2026-02-06T10:30:00Z"
  },
  ...
]
```

### Create Category
```
POST /admin/categories
Authorization: Bearer <token>

Body:
{
  "name": "New Category",
  "description": "Category description"
}

Response (201):
{
  "id": 6,
  "name": "New Category",
  "description": "Category description",
  "created_at": "2026-02-06T10:30:00Z"
}
```

### Update Category
```
PUT /admin/categories/:id
Authorization: Bearer <token>

Body (all fields optional):
{
  "name": "Updated Category",
  "description": "Updated description"
}

Response (200):
{
  "id": 6,
  "name": "Updated Category",
  "description": "Updated description",
  "created_at": "2026-02-06T10:30:00Z"
}
```

### Delete Category
```
DELETE /admin/categories/:id
Authorization: Bearer <token>

Response (200):
{
  "message": "Category deleted",
  "category": {
    "id": 6,
    "name": "Deleted Category",
    ...
  }
}
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Missing required fields"
}
```

### 401 Unauthorized
```json
{
  "error": "Invalid token"
}
```

### 403 Forbidden
```json
{
  "error": "Admin access required"
}
```

### 404 Not Found
```json
{
  "error": "Product not found"
}
```

### 409 Conflict
```json
{
  "error": "Email already exists"
}
```

### 500 Internal Server Error
```json
{
  "error": "Database error"
}
```

---

## HTTP Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request succeeded |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Authentication required |
| 403 | Forbidden - Insufficient permissions |
| 404 | Not Found - Resource doesn't exist |
| 409 | Conflict - Resource already exists |
| 500 | Server Error - Database or server error |

---

## Sample cURL Requests

### Register
```bash
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123",
    "first_name": "John",
    "last_name": "Doe"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "user@example.com",
    "password": "password123"
  }'
```

### Get All Products
```bash
curl http://localhost:5000/api/products
```

### Create Order (with token)
```bash
curl -X POST http://localhost:5000/api/orders \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "items": [
      {"product_id": 1, "quantity": 2},
      {"product_id": 3, "quantity": 1}
    ]
  }'
```

### Create Product (admin)
```bash
curl -X POST http://localhost:5000/api/admin/products \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ADMIN_TOKEN_HERE" \
  -d '{
    "category_id": 1,
    "name": "New Bike",
    "description": "Awesome bike",
    "price": 2499.99,
    "stock_quantity": 20,
    "image_url": "https://..."
  }'
```

---

## Rate Limiting

Currently no rate limiting. For production, consider implementing:
- Redis-based rate limiting
- Per-IP rate limits (100 requests/minute)
- Per-user rate limits (1000 requests/hour)

---

## Pagination

Currently returns all results. For production, consider:
- Limit parameter (default 50, max 100)
- Offset parameter for pagination
- Cursor-based pagination for large datasets

---

## Search & Filtering

Currently not implemented. Future enhancements:
- Search by product name
- Filter by price range
- Filter by category
- Sort by price, popularity, newest

---

## Webhooks

Not implemented. Future considerations:
- Order status webhooks
- Inventory alerts
- New product notifications

---

End of API Documentation
