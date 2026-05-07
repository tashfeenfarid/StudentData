# 🎓 EduTrack — Student Management System

A clean, modern student management app built with **FastAPI** + **HTML/CSS**.

## 📁 Project Structure

```
student_app/
├── main.py               # FastAPI application (routes, logic)
├── requirements.txt      # Python dependencies
├── templates/
│   └── index.html        # Jinja2 HTML template
└── static/
    └── style.css         # Stylesheet
```

## 🚀 Setup & Run

### 1. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the server
```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --reload
```

### 4. Open in browser
```
http://localhost:8000
```

## 🔗 API Endpoints

| Method | URL                        | Description          |
|--------|----------------------------|----------------------|
| GET    | `/`                        | Main UI              |
| POST   | `/add`                     | Add a student        |
| POST   | `/delete/{student_id}`     | Delete a student     |
| GET    | `/api/students`            | List all (JSON)      |
| GET    | `/api/students/{id}`       | Get one student (JSON) |
| GET    | `/docs`                    | Swagger API docs     |

## ✨ Features
- Add students with ID, Name, and Course
- Delete students from the table
- Duplicate ID validation
- Live student count in header
- JSON REST API alongside the HTML UI
- Auto-dismiss success/error alerts
