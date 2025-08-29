# Portfolio-Webpage
A personal portfolio website built with Django, featuring a contact form, project showcase, and responsive design. Includes backend database integration to store messages.

# 🌐 Personal Portfolio Website (Django)

This is a **personal portfolio website** built using **Django** as the backend framework.  
It showcases my **projects, skills, and contact form** with database integration.  

## ✨ Features
- Responsive portfolio design
- Project showcase (Weather App, Snake Game, Language Translator, etc.)
- Contact form with database storage
- Django-powered backend
- Admin panel to view contact submissions

## 🛠️ Tech Stack
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Django (Python)  
- **Database:** SQLite (default)  

## 📂 Project Structure

portfolio/ # Main Django project
├── portfolioapp/ # App containing views, models, urls
│ ├── templates/ # HTML templates (home.html, etc.)
│ ├── models.py # Contact form database model
│ ├── views.py # Logic for handling requests
│ └── urls.py # App-level routing
└── manage.py # Django management script


## ⚙️ Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/portfolio.git
   cd portfolio

2. Create a virtual environment and activate it:
python -m venv venv
venv\Scripts\activate   # For Windows
source venv/bin/activate  # For Mac/Linux

3. Install dependencies:
pip install -r requirements.txt

4. Run migrations:
python manage.py makemigrations
python manage.py migrate

5. Start development server:
python manage.py runserver

6. Open in browser:
👉 http://127.0.0.1:8000/

📬 Contact Form Demo

Name: Rahul Sharma

Email: rahulsharma@example.com

Phone: 9876543210

Message: Hi, I came across your profile and found it really interesting. Please reach out if you’re interested.

👤 Author

Ayush Jagaddeb
