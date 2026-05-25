# 🎓 Virtual Space — Educational LinkedIn Platform
> Built with Python, Django, Django REST Framework, SQLite

---

## 📁 Project Structure

```
virtualspace/
├── manage.py
├── requirements.txt
├── settings.py
├── urls.py
├── db.sqlite3          ← auto-created after migration
├── users/              ← Auth, Profiles, Skills, Notifications
├── projects/           ← Project Showcase
├── courses/            ← Courses, Modules, Lessons, Enrollments
├── connections/        ← Networking (Connect / Accept / Suggest)
├── jobs/               ← Job & Internship Board
└── feed/               ← Posts, Likes, Comments
```

---

## ⚙️ Setup — Step by Step

### Step 1: Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### Step 2: Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run migrations (creates db.sqlite3)
```bash
python manage.py makemigrations users projects courses connections jobs feed
python manage.py migrate
```

### Step 4: Create a superuser (for Django Admin)
```bash
python manage.py createsuperuser
```

### Step 5: Start the server
```bash
python manage.py runserver
```

Your API is live at: **http://127.0.0.1:8000/**
Django Admin at: **http://127.0.0.1:8000/admin/**

---

## 🔑 API Endpoints

### Auth
| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/users/register/` | Register new user |
| POST | `/api/auth/login/` | Login → get JWT token |
| POST | `/api/auth/refresh/` | Refresh JWT token |

### Users & Profiles
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/users/<id>/` | View any user's profile |
| GET/PUT | `/api/users/me/profile/` | View/edit my profile |
| GET | `/api/users/search/?q=name` | Search users |
| GET | `/api/users/skills/` | List all skills |
| POST | `/api/users/me/skills/` | Add skill to my profile |
| DELETE | `/api/users/me/skills/<id>/` | Remove skill |
| POST | `/api/users/<id>/endorse/<skill_id>/` | Endorse someone's skill |
| GET | `/api/users/notifications/` | My notifications |
| PUT | `/api/users/notifications/read/` | Mark all as read |

### Projects
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/projects/` | Browse all projects |
| POST | `/api/projects/` | Create project |
| GET | `/api/projects/mine/` | My projects |
| GET/PUT/DELETE | `/api/projects/<id>/` | Project detail |
| POST | `/api/projects/<id>/like/` | Like/unlike project |
| POST | `/api/projects/<id>/comments/` | Comment on project |

### Courses
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/courses/` | Browse courses |
| POST | `/api/courses/` | Create course (teacher) |
| GET/PUT/DELETE | `/api/courses/<id>/` | Course detail |
| POST | `/api/courses/<id>/enroll/` | Enroll in course |
| GET | `/api/courses/me/enrolled/` | My enrolled courses |
| POST | `/api/courses/lessons/<id>/complete/` | Mark lesson complete |

### Connections
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/connections/` | My connections |
| GET | `/api/connections/pending/` | Pending requests |
| GET | `/api/connections/suggestions/` | People you may know |
| POST | `/api/connections/request/<user_id>/` | Send request |
| PUT | `/api/connections/<id>/respond/` | Accept/reject request |

### Jobs & Internships
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/jobs/` | Browse jobs |
| POST | `/api/jobs/` | Post a job |
| GET/PUT/DELETE | `/api/jobs/<id>/` | Job detail |
| POST | `/api/jobs/<id>/apply/` | Apply for job |
| GET | `/api/jobs/me/applications/` | My applications |
| PUT | `/api/jobs/applications/<id>/status/` | Update status (poster) |

### Feed
| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/feed/` | My personalized feed |
| POST | `/api/feed/posts/` | Create post |
| GET/PUT/DELETE | `/api/feed/posts/<id>/` | Post detail |
| POST | `/api/feed/posts/<id>/like/` | Like/unlike post |
| POST | `/api/feed/posts/<id>/comments/` | Comment on post |

---

## 🔐 Using the API (with JWT)

**1. Register:**
```json
POST /api/users/register/
{
  "username": "rahul",
  "email": "rahul@college.edu",
  "password": "mypassword123",
  "role": "student"
}
```

**2. Login to get token:**
```json
POST /api/auth/login/
{
  "username": "rahul",
  "password": "mypassword123"
}
```
→ Returns `access` and `refresh` tokens.

**3. Use token in every request:**
```
Authorization: Bearer <access_token>
```

---

## 🧠 Key Features Explained

### ✅ Auto Skill Endorsement
When you complete a course (100% progress), all skills linked to that course are automatically added and endorsed on your profile.

### 👥 Smart Feed
Your feed shows posts only from you and your accepted connections — just like LinkedIn.

### 💡 Connection Suggestions
The suggestions endpoint returns users you are NOT yet connected with — great for "People You May Know".

### 🔔 Notifications
Every major action (like, comment, connection, job update, endorsement) creates a notification for the relevant user.

---

## 🚀 What to Build Next

1. **Frontend** — React or plain HTML/CSS that calls these APIs
2. **Messages** — Direct messaging between connections
3. **Search** — Full-text search across projects, courses, jobs
4. **Deploy** — Use Railway or Render (free, supports Python + SQLite/PostgreSQL)

---

*Virtual Space — Learn. Connect. Grow.* 🎓
