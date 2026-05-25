# 🎓 Virtual Space — Complete Project
> Educational Professional Network | Like LinkedIn but for Students & Teachers

---

## 📁 Project Structure

```
VirtualSpace-Complete/
├── backend/        ← Django REST API
│   ├── manage.py
│   ├── settings.py
│   ├── requirements.txt
│   ├── users/
│   ├── projects/
│   ├── courses/
│   ├── connections/
│   ├── jobs/
│   └── feed/
└── frontend/       ← HTML/CSS/JS Website
    ├── index.html       ← Login & Register
    ├── dashboard.html   ← Home Feed
    ├── projects.html    ← Projects
    ├── courses.html     ← Courses
    └── jobs.html        ← Jobs & Internships
```

---

## ⚙️ How to Run — Step by Step

### Step 1 — Open this folder in VS Code
- Open VS Code
- File → Open Folder → select VirtualSpace-Complete

### Step 2 — Open Terminal (Ctrl + `)

### Step 3 — Go into backend folder
```bash
cd backend
```

### Step 4 — Create virtual environment
```bash
py -3.11 -m venv venv
```

### Step 5 — Activate virtual environment
```bash
venv\Scripts\activate
```
You will see (venv) at the start ✅

### Step 6 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 7 — Go into inner virtualspace folder
```bash
cd virtualspace
```

### Step 8 — Create database
```bash
python manage.py makemigrations users projects courses connections jobs feed
python manage.py migrate
```

### Step 9 — Create admin account
```bash
python manage.py createsuperuser
```
Enter username, email, password when asked.

### Step 10 — Start the server
```bash
python manage.py runserver
```
Server runs at: http://127.0.0.1:8000/
Keep this terminal open!

### Step 11 — Open the frontend
- Go to File Explorer
- Open VirtualSpace-Complete → frontend
- Double click index.html
- Login with your admin account

---

## 🌐 Pages

| Page | URL |
|------|-----|
| Login/Register | index.html |
| Feed | dashboard.html |
| Projects | projects.html |
| Courses | courses.html |
| Jobs | jobs.html |
| Admin Panel | http://127.0.0.1:8000/admin/ |

---

## 🔑 Default Login
After createsuperuser, use whatever username/password you set.

---

*Virtual Space — Learn. Connect. Grow. 🎓*
