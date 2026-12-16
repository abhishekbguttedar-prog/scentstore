# ScentStore – Online Perfume Shopping Platform

A practice e-commerce application with an HTML/CSS/JavaScript frontend, Python Flask REST API and PostgreSQL database.

## Team ownership
- Frontend team: `frontend/`
- Backend team: `backend/`
- Database team: `database/`
- DevOps team: Git/GitHub, Docker, Docker Compose, GitHub Actions and Nginx integration.

## Features
- Product catalogue and product details
- Customer registration and login
- Add/remove cart items
- Place orders and view order history
- PostgreSQL persistence
- Backend health endpoint: `/api/health`

## API routes
- `GET /api/health`
- `GET /api/products`, `GET /api/products/<id>`
- `POST /api/auth/register`, `POST /api/auth/login`
- `GET /api/cart`, `POST /api/cart/items`, `DELETE /api/cart/items/<product_id>`
- `POST /api/orders`, `GET /api/orders`

## Database
The PostgreSQL initialization scripts are in `database/`. Run `schema.sql` before `sample_data.sql`.

## Important practice notes
This is a learning application, not production-ready commerce software. It does not process real payments. Before any public production deployment, add a managed secret store, HTTPS, robust token expiry/revocation, rate limiting, CSRF protections where applicable, audit logging, database migrations, stronger automated tests and a payment provider's hosted checkout. Replace all development credentials and secret keys.
