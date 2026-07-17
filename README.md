<<<<<<< HEAD
# Task Management API (Django REST Framework)

A complete, production-ready Full-Stack Task Management API built using **Django**, **Django REST Framework (DRF)**, **SimpleJWT (JWT Authentication)**, and **SQLite**. 

This system enforces strict resource isolation (users can only access, modify, or delete their own tasks), supports complex criteria filtering, title searching, and date-based ordering, and passes a comprehensive suite of 20 unit tests covering security permissions, custom model validations, and authentication flows.

---

## Technical Stack

* **Language**: Python 3.8+
* **Framework**: Django 5.x
* **API Development**: Django REST Framework (DRF)
* **Authentication**: SimpleJWT (JSON Web Tokens)
* **Database**: SQLite (default, easily switchable to PostgreSQL/MySQL)
* **Filtering**: django-filter

---

## Project Structure

```text
mangement_project/
├── requirements.txt         # Project dependencies
├── manage.py                # Django CLI tool
├── db.sqlite3               # Database file (generated after migrations)
├── task_manager/
│   ├── settings.py          # Core settings, JWT, DRF config
│   ├── urls.py              # Root URL router mapping
│   └── wsgi.py
├── users/
│   ├── models.py            # Custom User model
│   ├── serializers.py       # Reg, profile, password change serializers
│   ├── views.py             # User controllers
│   ├── urls.py              # User router urls
│   ├── admin.py             # Django Admin registration
│   └── tests.py             # Authentication & profile unit tests
└── tasks/
    ├── models.py            # Task model
    ├── serializers.py       # Task serializers & validations
    ├── views.py             # TaskViewSet controllers
    ├── urls.py              # Task router urls
    ├── permissions.py       # IsOwner custom security guard
    ├── filters.py           # Custom TaskFilter class
    ├── admin.py             # Task admin panel options
    └── tests.py             # Task CRUD, filters, and permission tests
```

---

## Installation & Setup Guide

### 1. Clone or Copy the Repository
Navigate to the root folder `mangement_project` in your terminal.

### 2. Set Up a Virtual Environment
Create and activate a Python virtual environment to isolate project packages.

**On Windows:**
```bash
python -m venv venv
.\venv\Scripts\activate
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
Generate the SQLite database schema.
```bash
python manage.py migrate
```

### 5. Create a Superuser (Optional)
To access the Django Admin panel (`http://127.0.0.1:8000/admin/`):
```bash
python manage.py createsuperuser
```

### 6. Run the Development Server
```bash
python manage.py runserver
```
The server will start running locally at `http://127.0.0.1:8000/`.

---

## Running Unit Tests

To run the automated test suite containing 20 tests:
```bash
python manage.py test
```
All tests verify endpoint status codes, JWT claims, custom date validations, and ownership isolation.

---

## API Documentation

### Authentication Endpoints

#### 1. User Registration
* **Endpoint**: `POST /api/register/`
* **Access**: Public
* **Request Body**:
```json
{
  "username": "developer1",
  "email": "developer1@example.com",
  "password": "SecurePassword123",
  "first_name": "Senior",
  "last_name": "Developer"
}
```
* **Response (201 Created)**:
```json
{
  "id": 2,
  "username": "developer1",
  "email": "developer1@example.com",
  "first_name": "Senior",
  "last_name": "Developer"
}
```

#### 2. User Login (Obtain JWT)
* **Endpoint**: `POST /api/login/`
* **Access**: Public
* **Request Body**:
```json
{
  "username": "developer1",
  "password": "SecurePassword123"
}
```
* **Response (200 OK)**:
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsIn...",
  "access": "eyJhbGciOiJIUzI1NiIsIn..."
}
```
> **Note**: For all subsequent tasks API requests, you must include the `access` token in the header:
> `Authorization: Bearer <access_token>`

#### 3. Token Refresh
* **Endpoint**: `POST /api/token/refresh/`
* **Access**: Public
* **Request Body**:
```json
{
  "refresh": "<refresh_token>"
}
```
* **Response (200 OK)**:
```json
{
  "access": "new_eyJhbGciOiJIUzI1NiIsIn..."
}
```

#### 4. Get/Update User Profile
* **Endpoint**: `GET` / `PUT` / `PATCH` `/api/profile/`
* **Access**: Authenticated (JWT)
* **Request Header**: `Authorization: Bearer <access_token>`
* **Response (200 OK)**:
```json
{
  "id": 2,
  "username": "developer1",
  "email": "developer1@example.com",
  "first_name": "Senior",
  "last_name": "Developer"
}
```

#### 5. Change Password
* **Endpoint**: `POST /api/change-password/`
* **Access**: Authenticated (JWT)
* **Request Body**:
```json
{
  "old_password": "SecurePassword123",
  "new_password": "NewStrongPassword456"
}
```
* **Response (200 OK)**:
```json
{
  "detail": "Password has been changed successfully."
}
```

---

### Task Management Endpoints

All task endpoints require the header `Authorization: Bearer <access_token>`.

#### 1. Create a Task
* **Endpoint**: `POST /api/tasks/`
* **Request Body**:
```json
{
  "title": "Deploy DRF API to Production",
  "description": "Configure static files and Gunicorn.",
  "status": "In Progress",
  "priority": "High",
  "due_date": "2026-07-20"
}
```
* **Response (201 Created)**:
```json
{
  "id": 1,
  "owner": "developer1",
  "title": "Deploy DRF API to Production",
  "description": "Configure static files and Gunicorn.",
  "status": "In Progress",
  "priority": "High",
  "due_date": "2026-07-20",
  "created_at": "2026-07-11T12:00:00.000Z",
  "updated_at": "2026-07-11T12:00:00.000Z"
}
```

#### 2. Get All Tasks
* **Endpoint**: `GET /api/tasks/`
* **Response (200 OK)**:
```json
[
  {
    "id": 1,
    "owner": "developer1",
    "title": "Deploy DRF API to Production",
    "description": "Configure static files and Gunicorn.",
    "status": "In Progress",
    "priority": "High",
    "due_date": "2026-07-20",
    "created_at": "2026-07-11T12:00:00.000Z",
    "updated_at": "2026-07-11T12:00:00.000Z"
  }
]
```

#### 3. Get Single Task
* **Endpoint**: `GET /api/tasks/{id}/`
* **Response (200 OK)**:
```json
{
  "id": 1,
  "owner": "developer1",
  "title": "Deploy DRF API to Production",
  "description": "Configure static files and Gunicorn.",
  "status": "In Progress",
  "priority": "High",
  "due_date": "2026-07-20",
  "created_at": "2026-07-11T12:00:00.000Z",
  "updated_at": "2026-07-11T12:00:00.000Z"
}
```

#### 4. Update Task (Full & Partial)
* **Endpoint**: `PUT` or `PATCH` `/api/tasks/{id}/`
* **Request Body (PATCH)**:
```json
{
  "status": "Completed"
}
```
* **Response (200 OK)**:
```json
{
  "id": 1,
  "owner": "developer1",
  "title": "Deploy DRF API to Production",
  "description": "Configure static files and Gunicorn.",
  "status": "Completed",
  "priority": "High",
  "due_date": "2026-07-20",
  "created_at": "2026-07-11T12:00:00.000Z",
  "updated_at": "2026-07-11T12:15:30.000Z"
}
```

#### 5. Delete Task
* **Endpoint**: `DELETE /api/tasks/{id}/`
* **Response (204 No Content)**: Empty body.

---

### Filtering, Searching, and Ordering Examples

* **Filter by Status**:
  `GET /api/tasks/?status=Completed`
* **Filter by Priority**:
  `GET /api/tasks/?priority=High`
* **Filter by Due Date**:
  `GET /api/tasks/?due_date=2026-07-20`
* **Search by Title**:
  `GET /api/tasks/?search=Deploy`
* **Order by Created Date (Ascending)**:
  `GET /api/tasks/?ordering=created_at`
* **Order by Created Date (Descending)**:
  `GET /api/tasks/?ordering=-created_at`
* **Combining Parameters**:
  `GET /api/tasks/?status=In Progress&priority=High&search=Deploy&ordering=-created_at`

---

## Validation & Business Rules

1. **Required Fields**: Task `title` and `due_date` are mandatory during creation.
2. **Title Length Constraints**: Task `title` cannot exceed 100 characters.
3. **Due Date Bounds**: Task `due_date` cannot be in the past. If a user sets a past date, the server returns an HTTP 400 Bad Request:
```json
{
  "due_date": [
    "Due date cannot be in the past."
  ]
}
```
4. **Ownership Security**: 
   - A user can only view their own tasks.
   - Any attempt to view, edit, or delete another user's task results in an HTTP 404 Not Found (as a security measure to prevent resource enumerations).

---

## Postman Collection

Copy the JSON content below and save it as `task_management.postman_collection.json`. Import it directly into Postman to test all endpoints easily.

```json
{
	"info": {
		"_postman_id": "0d2c6742-b05f-47bd-b2a1-6a2c206f2308",
		"name": "Task Management API",
		"description": "Postman Collection for Full-Stack Task Management API",
		"schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
	},
	"item": [
		{
			"name": "Authentication",
			"item": [
				{
					"name": "User Registration",
					"request": {
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"username\": \"testuser1\",\n    \"email\": \"testuser1@example.com\",\n    \"password\": \"SecurePassword123\",\n    \"first_name\": \"John\",\n    \"last_name\": \"Doe\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/register/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"register",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "User Login (Obtain Tokens)",
					"event": [
						{
							"listen": "test",
							"script": {
								"exec": [
									"var jsonData = pm.response.json();",
									"pm.environment.set(\"access_token\", jsonData.access);",
									"pm.environment.set(\"refresh_token\", jsonData.refresh);"
								],
								"type": "text/javascript"
							}
						}
					],
					"request": {
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"username\": \"testuser1\",\n    \"password\": \"SecurePassword123\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/login/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"login",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Token Refresh",
					"request": {
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"refresh\": \"{{refresh_token}}\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/token/refresh/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"token",
								"refresh",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Get User Profile",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"url": {
							"raw": "{{base_url}}/api/profile/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"profile",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Change Password",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"old_password\": \"SecurePassword123\",\n    \"new_password\": \"NewSecurePassword123\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/change-password/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"change-password",
								""
							]
						}
					},
					"response": []
				}
			]
		},
		{
			"name": "Tasks",
			"item": [
				{
					"name": "Create Task",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "POST",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"title\": \"Implement JWT Auth\",\n    \"description\": \"Configure SimpleJWT views and integrate into tasks endpoints.\",\n    \"status\": \"In Progress\",\n    \"priority\": \"High\",\n    \"due_date\": \"2026-07-15\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/tasks/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Get All Tasks",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"url": {
							"raw": "{{base_url}}/api/tasks/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Get Single Task",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"url": {
							"raw": "{{base_url}}/api/tasks/1/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								"1",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Update Task",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "PUT",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"title\": \"Implement JWT Auth - Updated\",\n    \"description\": \"Updated details\",\n    \"status\": \"Completed\",\n    \"priority\": \"High\",\n    \"due_date\": \"2026-07-20\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/tasks/1/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								"1",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Patch Task",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "PATCH",
						"header": [],
						"body": {
							"mode": "raw",
							"raw": "{\n    \"status\": \"Completed\"\n}",
							"options": {
								"raw": {
									"language": "json"
								}
							}
						},
						"url": {
							"raw": "{{base_url}}/api/tasks/1/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								"1",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Delete Task",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "DELETE",
						"header": [],
						"url": {
							"raw": "{{base_url}}/api/tasks/1/",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								"1",
								""
							]
						}
					},
					"response": []
				},
				{
					"name": "Filter and Order Tasks",
					"request": {
						"auth": {
							"type": "bearer",
							"bearer": [
								{
									"key": "token",
									"value": "{{access_token}}",
									"type": "string"
								}
							]
						},
						"method": "GET",
						"header": [],
						"url": {
							"raw": "{{base_url}}/api/tasks/?status=Completed&priority=High&ordering=-created_at",
							"host": [
								"{{base_url}}"
							],
							"path": [
								"api",
								"tasks",
								""
							],
							"query": [
								{
									"key": "status",
									"value": "Completed"
								},
								{
									"key": "priority",
									"value": "High"
								},
								{
									"key": "ordering",
									"value": "-created_at"
								}
							]
						}
					},
					"response": []
				}
			]
		}
	],
	"variable": [
		{
			"key": "base_url",
			"value": "http://127.0.0.1:8000",
			"type": "string"
		}
	]
}
```
=======
# task-management-api
A Full-Stack Task Management REST API built with Django REST Framework featuring JWT authentication, user registration, task CRUD operations, filtering, permissions, and SQLite database.
>>>>>>> cb02e0a3067c7e2933673a7a22bd594180605847
# sample-project
