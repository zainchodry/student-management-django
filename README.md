# 🎓 Oscar Student Management System

A Django-based web application for managing students, departments, and their learnings.  
It includes features to add, view, and filter students by **first name**, **last name**, **email**, **department**, and **learnings**.

---

## 🚀 Features

- ✅ Add, edit, delete, and view student records  
- ✅ Filter students dynamically by multiple fields  
- ✅ Responsive, Bootstrap 5–based UI  
- ✅ Authentication (login required for filtering)  
- ✅ Modern table design with hover effects  
- ✅ Secure and easy-to-extend code structure  

---

## 🛠️ Tech Stack

| Component | Technology |
|------------|-------------|
| **Backend** | Django 4.x / Python 3.8+ |
| **Frontend** | HTML, Bootstrap 5, Jinja2 Templates |
| **Database** | SQLite (default) |
| **Authentication** | Django’s built-in auth system |
| **Deployment-ready** | Works on Heroku, Render, or any WSGI server |

---

## 📂 Project Structure

```
OscarStudentManagement/
│
├── oscar/                   # Main Django app
│   ├── migrations/
│   ├── templates/
│   │   ├── base.html
│   │   ├── add.html
│   │   ├── view.html
│   │   └── filter.html
│   ├── static/              # CSS, JS, and images
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── manage.py
├── db.sqlite3
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/student-management-django.git
cd student-management-django
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser
```bash
python manage.py createsuperuser
```

### 6. Start the development server
```bash
python manage.py runserver
```

Then visit:  
👉 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## 🧑‍💻 Models Overview

### `Student` Model
| Field | Type | Description |
|-------|------|-------------|
| firstname | CharField | Student’s first name |
| lastname | CharField | Student’s last name |
| email | EmailField | Student’s email |
| phone | CharField | Contact number |
| department | CharField | Department name |
| learnings | ManyToManyField | Related learnings (subjects, courses) |
| address | TextField | Student’s address |
| enrollment_date | DateField | Enrollment date |

---

## 🔍 Filtering Functionality

The **filter page** allows searching students using any combination of fields.  
It supports partial, case-insensitive matching (e.g., typing "ali" finds "Ali Raza").

**Filter View Example:**
```python
@login_required
def filter_employee(request):
    students = Student.objects.all()
    first_name = request.GET.get('firstname', '').strip()
    last_name = request.GET.get('lastname', '').strip()
    email = request.GET.get('email', '').strip()
    learnings = request.GET.get('learnings', '').strip()
    departments = request.GET.get('department', '').strip()

    if first_name:
        students = students.filter(firstname__icontains=first_name)
    if last_name:
        students = students.filter(lastname__icontains=last_name)
    if email:
        students = students.filter(email__icontains=email)
    if learnings:
        students = students.filter(learnings__name__icontains=learnings)
    if departments:
        students = students.filter(department__icontains=departments)

    return render(request, "view.html", {'students': students})
```

---

## 🧠 Future Enhancements

- 🔹 Pagination for large student lists  
- 🔹 Export filtered data to Excel/PDF  
- 🔹 AJAX-based live search  
- 🔹 Role-based permissions (Admin/Teacher/Student)  

---

## 📸 Screenshots (placeholders)

- 🧾 **Filter Page:** filter.html – form-based filtering  
- 📋 **Student List:** view.html – displays filtered results  

---

## 🏁 Author

**Developed by:** Zain Choudry  
📧 Email: [razzaqzain546@gmail.com]  
💼 GitHub: [github.com/zainchodry](https://github.com/zainchodry)

---

## 📜 License

This project is licensed under the MIT License – see the LICENSE file for details.