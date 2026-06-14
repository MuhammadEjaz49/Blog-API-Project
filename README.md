# Blog API Project 🚀

A RESTful Blog API built with **FastAPI**, providing user authentication, blog management, and CRUD operations. This project demonstrates modern backend development practices using FastAPI, SQLAlchemy, Pydantic, and JWT authentication.

## 📌 Features

* User Registration and Login
* JWT Token Authentication
* Create, Read, Update, and Delete Blogs
* Password Hashing with Bcrypt
* SQLAlchemy ORM Integration
* Pydantic Data Validation
* Dependency Injection
* Interactive API Documentation with Swagger UI
* PostgreSQL Database Support
* Modular Project Structure

## 🛠️ Tech Stack

* FastAPI
* Python 3.10+
* SQLAlchemy
* Pydantic
* Passlib (Bcrypt)
* JWT Authentication
* Uvicorn
* PostgreSQL

## 📂 Project Structure

```text
Blog-API-Project/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── auth.py
└── README.md
```

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/Blog-API-Project.git
cd Blog-API-Project
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## 📖 API Documentation

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

ReDoc:

```text
http://127.0.0.1:8000/redoc
```

## 🔐 Authentication

The API uses JWT-based authentication.

1. Register a new user.
2. Login using credentials.
3. Receive an access token.
4. Authorize requests using:

```text
Bearer <your_access_token>
```

## 📚 API Endpoints

### Authentication

| Method | Endpoint | Description |
| ------ | -------- | ----------- |
| POST   | /login   | User Login  |

### Users

| Method | Endpoint   | Description      |
| ------ | ---------- | ---------------- |
| POST   | /user      | Create User      |
| GET    | /user/{id} | Get User Details |

### Blogs

| Method | Endpoint   | Description    |
| ------ | ---------- | -------------- |
| GET    | /blog      | Get All Blogs  |
| GET    | /blog/{id} | Get Blog by ID |
| POST   | /blog      | Create Blog    |
| PUT    | /blog/{id} | Update Blog    |
| DELETE | /blog/{id} | Delete Blog    |

## 🔒 Security

* JWT tokens are used for authentication.
* Protected routes require authorization.

## 👨‍💻 Author

**Muhammad Ejaz**

GitHub: https://github.com/MuhammadEjaz49

## 📄 License

This project is licensed under the MIT License.
