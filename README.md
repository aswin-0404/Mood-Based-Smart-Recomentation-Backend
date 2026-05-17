# Mood-Based Smart Recommendation System - Backend

## Overview

The Mood-Based Smart Recommendation System is a full-stack web application that allows users to manage moods, organize songs, track mood history, and receive personalized song recommendations.

This repository contains the backend API built using FastAPI and PostgreSQL.

The backend provides:

* JWT authentication using HTTPOnly cookies
* User-specific mood and song management
* Mood tracking system
* Dynamic recommendation system
* Analytics and activity insights
* RESTful APIs

---

## Features

### Authentication

* User registration
* User login/logout
* JWT-based authentication
* HTTPOnly cookie authentication
* Protected routes

### Mood Management

* Create moods
* View moods
* Update moods
* Delete moods

### Song Management

* Add songs under moods
* Edit songs
* Delete songs
* Filter songs by:

  * Energy level
  * Tags
* Search songs by title

### Mood Tracking

* Log current mood
* View mood history
* Delete mood logs
* Track recent mood activities

### Recommendations

* Dynamic song recommendations
* Recommendations based on mood activity
* Personalized recommendation system

### Analytics

* Mood usage trends
* Weekly activity insights
* Most logged moods
* Mood tracking statistics

---

## Tech Stack

* FastAPI
* PostgreSQL
* SQLAlchemy
* Alembic
* Supabase PostgreSQL
* JWT Authentication
* Passlib
* Python-Jose

---

## Project Structure

```bash
app/
│
├── auth/
│   ├── hashing.py
│   ├── jwt_handler.py
│   └── oauth2.py
│
├── models/
│   ├── user_model.py
│   ├── mood_model.py
│   ├── song_model.py
│   └── mood_log_model.py
│
├── routes/
│   ├── auth_route.py
│   ├── user_route.py
│   ├── mood_route.py
│   ├── song_route.py
│   ├── mood_log_route.py
│   ├── recommendation_route.py
│   └── analytics_route.py
│
├── schemas/
│   ├── user_schema.py
│   ├── mood_schema.py
│   ├── song_schema.py
│   └── mood_log_schema.py
│
├── services/
│   ├── auth_service.py
│   ├── mood_service.py
│   ├── song_service.py
│   ├── mood_log_service.py
│   ├── recommendation_service.py
│   └── analytics_service.py
│
├── config/
├── utils/
├── database.py
└── main.py
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/aswin-0404/Mood-Based-Smart-Recomentation-Backend.git
```

### Navigate to Backend Directory

```bash
cd backend
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv
```

Activate virtual environment:

```bash
venv\Scripts\activate
```

#### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file inside the backend directory.

```env
DATABASE_URL=your_postgresql_database_url
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

##

### Run Development Server

```bash
uvicorn app.main:app --reload
```

Backend server runs at:

```text
http://127.0.0.1:8000
```

---

## API Documentation

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Authentication Flow

```text
User Login
    ↓
Backend validates credentials
    ↓
JWT token generated
    ↓
JWT stored in HTTPOnly cookie
    ↓
Protected routes validate token
```

---

## Database Relationships

```text
User
  ↓
Many Moods
  ↓
Many Songs

User
  ↓
Many Mood Logs
```

---

## Recommendation System

The recommendation system dynamically suggests songs based on:

* Recent mood logs
* Frequently logged moods
* User activity patterns

Recommendations are personalized and non-static.

---

## Analytics Features

The analytics module provides:

* Mood usage trends
* Total mood logs
* Most logged mood
* Weekly activity statistics

---

## Main API Endpoints

### Authentication

| Method | Endpoint       | Description   |
| ------ | -------------- | ------------- |
| POST   | /auth/register | Register user |
| POST   | /auth/login    | Login user    |
| POST   | /auth/logout   | Logout user   |

---

### Users

| Method | Endpoint  | Description            |
| ------ | --------- | ---------------------- |
| GET    | /users/me | Current logged-in user |

---

### Moods

| Method | Endpoint    |
| ------ | ----------- |
| POST   | /moods      |
| GET    | /moods      |
| PUT    | /moods/{id} |
| DELETE | /moods/{id} |

---

### Songs

| Method | Endpoint    |
| ------ | ----------- |
| POST   | /songs      |
| GET    | /songs      |
| PUT    | /songs/{id} |
| DELETE | /songs/{id} |

---

### Mood Logs

| Method | Endpoint        |
| ------ | --------------- |
| POST   | /mood-logs      |
| GET    | /mood-logs      |
| DELETE | /mood-logs/{id} |

---

### Recommendations

| Method | Endpoint         |
| ------ | ---------------- |
| GET    | /recommendations |

---

### Analytics

| Method | Endpoint                |
| ------ | ----------------------- |
| GET    | /analytics/get-trends   |
| GET    | /analytics/log-activity |

---

## Security Features

* Password hashing using Passlib
* JWT authentication
* HTTPOnly cookie authentication
* Protected routes
* User-specific data access
* Input validation using Pydantic

##

---

##
