# 🚀 Task API

A simple **CRUD (Create, Read, Update, Delete) REST API** built using **FastAPI** as part of the **FlyRank Backend AI Engineering – Week 2 Assignment**.

This project demonstrates REST API development, request validation, proper HTTP status codes, and interactive API documentation using **Swagger UI**.

---

# 📌 Features

- ✅ Create Tasks
- ✅ Read All Tasks
- ✅ Read Task by ID
- ✅ Update Existing Tasks
- ✅ Delete Tasks
- ✅ Health Check Endpoint
- ✅ Interactive Swagger UI
- ✅ In-Memory Data Storage
- ✅ Request Validation using Pydantic
- ✅ Proper HTTP Status Codes

---

# 🛠️ Tech Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic

---

# 📂 Project Structure

```text
flyrank-task-api/
│── main.py
│── requirements.txt
│── README.md
│── swagger.png
│── .gitignore
└── venv/
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/Vishalkumar-14/flyrank-task-api.git
cd flyrank-task-api
```

## 2. Create a Virtual Environment

```bash
python -m venv venv
```

## 3. Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Run the Application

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

Open the following URL in your browser:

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
| GET | `/tasks/{task_id}` | Get Task by ID |
| POST | `/tasks` | Create a New Task |
| PUT | `/tasks/{task_id}` | Update a Task |
| DELETE | `/tasks/{task_id}` | Delete a Task |

---

# 📥 Example (cURL)

Create a new task using cURL:

```bash
curl -X POST http://127.0.0.1:8000/tasks \
-H "Content-Type: application/json" \
-d '{"title":"Learn FastAPI"}'
```

### Example Response

```json
{
    "id": 4,
    "title": "Learn FastAPI",
    "done": false
}
```

---

# 📸 Preview

FastAPI automatically provides an interactive Swagger UI where every endpoint can be tested directly from the browser.

---

# 📸 Swagger UI

After running the application, open:

```
http://127.0.0.1:8000/docs
```

You can test every endpoint directly from Swagger UI.

> Save a screenshot of the Swagger UI as **swagger.png** in the project folder.

![Swagger UI](swagger.png)

---

# ✅ Assignment Objectives Completed

- ✅ CRUD API using FastAPI
- ✅ RESTful Endpoints
- ✅ In-Memory Task Storage
- ✅ Request Validation with Pydantic
- ✅ Proper HTTP Status Codes (200, 201, 204, 404)
- ✅ Interactive Swagger UI
- ✅ Git Version Control
- ✅ Public GitHub Repository
- ✅ Professional Project Documentation

---

# 💡 Notes

- This project stores data **in memory**, so all tasks are reset whenever the server restarts.
- It is intended as a learning project to demonstrate REST API development with FastAPI.

---

# 👨‍💻 Author

**Vishal Kumar**

- GitHub: https://github.com/Vishalkumar-14
- Repository: https://github.com/Vishalkumar-14/flyrank-task-api

---

## ⭐ If you found this project useful, consider giving it a star!