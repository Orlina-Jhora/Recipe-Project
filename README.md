# 🍽️ 

A modern recipe management web application built with **Django** that allows users to browse, search, and discover delicious recipes through a clean and responsive interface. The project includes an admin dashboard where all website content can be managed dynamically without modifying the source code.

---

## ✨ Features

- Dynamic homepage managed from Django Admin
- Recipe listing page
- Recipe categories
- Search recipes by title
- Featured recipes section
- Latest recipes section
- Popular recipes section
- Responsive UI
- Contact page
- About page
- Site settings management
- Hero section management
- Image upload support
- Admin dashboard for content management

---

## 🛠️ Built With

- Python
- Django
- HTML5
- CSS3
- Bootstrap
- SQLite (default database)
- Django Admin

---

## 📁 Project Structure

```
FlavorForge-Django/
│
├── recipe_app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── templates/
│
├── static/
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/FlavorForge-Django.git
```

### 2. Navigate into the project

```bash
cd FlavorForge-Django
```

### 3. Create a virtual environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Apply migrations

```bash
python manage.py migrate
```

### 6. Create a superuser

```bash
python manage.py createsuperuser
```

### 7. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

## 🔑 Admin Panel

Visit

```
http://127.0.0.1:8000/admin/
```

From the admin panel you can manage:

- Site Settings
- Hero Section
- Categories
- Recipes
- About Page
- Features
- Contact Information

---

## 📌 Main Pages

- Home
- Recipes
- About
- Contact

---

## 🔍 Search & Filter

Users can:

- Search recipes by title
- Filter recipes by category

---

## 📷 Media Support

The project supports image uploads for:

- Recipe Images
- Category Images
- Hero Banner
- Website Logo

---

## 🚀 Future Improvements

- User authentication
- User favorites
- Recipe ratings
- Recipe comments
- Pagination
- Recipe API
- Dark mode
- Email notifications
- Recipe bookmarking
- Nutrition information

---

## 📄 Requirements

Install dependencies using:

```bash
pip install -r requirements.txt
```

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📜 License

This project is open source and available under the MIT License.

---

## 👨‍💻 Author

Developed with ❤️Orlina Jhora using Django.

If you found this project helpful, don't forget to ⭐ the repository!
