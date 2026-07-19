# 🚀 Task API

A simple **CRUD (Create, Read, Update, Delete) API** built using **FastAPI** as part of the **FlyRank Backend AI Engineering - Week 2 Assignment**.

This project demonstrates REST API development, request validation, HTTP status codes, and interactive API documentation using Swagger UI.

---

## 📌 Features

- ✅ Create Tasks
- ✅ Read All Tasks
- ✅ Read Task by ID
- ✅ Update Tasks
- ✅ Delete Tasks
- ✅ Health Check Endpoint
- ✅ Interactive Swagger UI
- ✅ In-Memory Data Storage
- ✅ Input Validation
- ✅ Proper HTTP Status Codes

---

## 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

---

## 📂 Project Structure

```text
flyrank-task-api/
│── main.py
│── requirements.txt
│── README.md
│── .gitignore
└── venv/
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Vishalkumar-14/flyrank-task-api.git
cd flyrank-task-api
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Server

```bash
uvicorn main:app --reload
```

The server will start at:

```
http://127.0.0.1:8000
```

---

# 📖 API Documentation

FastAPI automatically generates interactive API documentation.

Open:

```
http://127.0.0.1:8000/docs
```

---

# 📌 Available Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | API Information |
| GET | `/health` | Health Check |
| GET | `/tasks` | Get All Tasks |
| GET | `/tasks/{task_id}` | Get Task By ID |
| POST | `/tasks` | Create New Task |
| PUT | `/tasks/{task_id}` | Update Existing Task |
| DELETE | `/tasks/{task_id}` | Delete Task |

---

# 📥 Example Request

### Create Task

```http
POST /tasks
```

Request Body

```json
{
    "title": "Learn FastAPI"
}
```

Response

```json
{
    "id": 4,
    "title": "Learn FastAPI",
    "done": false
}
```

---

# 📸 Swagger UI

After running the server, open:

```
http://127.0.0.1:8000/docs
```

You can test every endpoint directly from Swagger UI.

> *(Optional: Add a screenshot of your Swagger UI here by uploading an image named `swagger.png` into the repository and using the markdown below.)*

```markdown
![Swagger UI](swagger.png)
```

---

# ✅ Assignment Objectives Completed

- CRUD API using FastAPI
- In-memory task storage
- Request validation
- HTTP status codes (200, 201, 204, 400, 404)
- Interactive Swagger UI
- Git version control
- Public GitHub repository

---

# 👨‍💻 Author

**Vishal Kumar**

- GitHub: https://github.com/Vishalkumar-14