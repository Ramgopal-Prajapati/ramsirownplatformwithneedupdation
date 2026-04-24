# RamSirDeviX - Technical Education Platform

**Technical Education for you, your friends, family, and career growth!**

Built with Django + SQLite + HTML/CSS/JS

---

## 🚀 Quick Setup

### Step 1 — Install Python (3.10+ recommended)
Download from: https://www.python.org/downloads/

### Step 2 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 3 — Run migrations (creates the database)
```bash
python manage.py migrate
```

### Step 4 — Seed sample data (courses, admin user, sample student)
```bash
python manage.py seed_data
```

### Step 5 — Start the development server
```bash
python manage.py runserver
```

### Step 6 — Open in browser
```
http://127.0.0.1:8000/
```

---

## 🔑 Default Login Credentials

| Role    | Username | Password  | URL                               |
|---------|----------|-----------|-----------------------------------|
| Admin   | admin    | admin123  | http://127.0.0.1:8000/admin/      |
| Student | student1 | student123| http://127.0.0.1:8000/login/      |

> ⚠️ **Change admin password after first login!**

---

## 📁 Project Structure

```
ramsirdevix/
├── manage.py
├── requirements.txt
├── db.sqlite3              ← Auto-created after migrate
├── media/                  ← Uploaded images
├── ramsirdevix/            ← Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── core/                   ← Main application
    ├── models.py           ← Database models
    ├── views.py            ← Page views
    ├── urls.py             ← URL routing
    ├── admin.py            ← Admin panel configuration
    ├── management/
    │   └── commands/
    │       └── seed_data.py ← Sample data seeder
    └── templates/core/     ← HTML templates
        ├── base.html
        ├── home.html
        ├── courses.html
        ├── course_detail.html
        ├── module_detail.html
        ├── dashboard.html
        ├── login.html
        ├── register.html
        ├── reviews.html
        ├── projects.html
        ├── about.html
        └── profile.html
```

---

## 🎛️ Admin Panel Features

Go to: **http://127.0.0.1:8000/admin/**

| Feature | What you can do |
|---------|----------------|
| **Courses** | Add, edit, delete courses. Set free/paid, level, duration, thumbnail |
| **Modules** | Add content, YouTube videos, images to each module |
| **Enrollments** | Approve/reject student enrollment requests |
| **Students** | Add students manually with username/password |
| **Reviews** | Approve/reject student reviews |
| **Demo Requests** | View and manage demo booking requests |
| **Projects** | Add student projects to showcase |

### How to Add a Course (Admin):
1. Login to `/admin/`
2. Click **Courses** → **Add Course**
3. Fill in title, slug (auto-fill), description, duration, type (free/paid)
4. Save, then click **Add Module** in the same form
5. For each module: add title, content text, YouTube URL, image

### How to Approve Enrollment:
1. Go to **Enrollments** in admin
2. Find the pending enrollment
3. Change **Status** from `Pending` → `Approved`
4. Or select multiple → Actions → "Approve selected enrollments"

### How to Add Student Manually:
1. Go to **Users** in admin → **Add User**
2. Set username and password
3. Save, then fill in First name, Last name, Email
4. The student can login at `/login/`

---

## 📱 Features

- ✅ Home page with hero, courses, reviews, projects sections
- ✅ Animated marquee: "Connect for Free Career Counseling +91-9753528324"
- ✅ Floating call button (left) + WhatsApp button (right)
- ✅ Free Career Counseling button (links to Google Form)
- ✅ Demo booking modal popup with WhatsApp integration
- ✅ Course listing with Free/Paid filter
- ✅ Course detail with Overview, Modules, Reviews tabs
- ✅ Module viewer with YouTube embed, images, content
- ✅ Student enrollment with admin approval workflow
- ✅ Module progress tracking
- ✅ Student dashboard with progress bars
- ✅ Student profile editing with avatar upload
- ✅ Review system (admin approval required)
- ✅ Projects showcase
- ✅ About page
- ✅ Register / Login / Logout
- ✅ Django Admin with full CRUD for everything
- ✅ Tech-themed dark UI with cyan/orange color scheme
- ✅ Fully responsive (mobile, tablet, desktop)

---

## 📞 Contact

- **Phone:** +91-9753528324
- **WhatsApp:** https://wa.me/919753528324
- **Email:** ramsirdevix@gmail.com
- **Portfolio:** https://ramgopal-prajapati.github.io/Ramgopal/
- **Free Counseling:** https://forms.gle/2NwK7zXw9v7p8ed99
