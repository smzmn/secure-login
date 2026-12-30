# Secure Login

A Django project for learning how to protect user accounts. Work in progress.

## Features
- Sign up, log in and log out
- Temporary lock after 5 failed login attempts (django-axes)
- Login records with time and IP address

## How to run
1. `python -m venv venv`
2. `venv\Scripts\activate`
3. `pip install -r requirements.txt`
4. Create a `.env` file with `SECRET_KEY='your-own-key'`
5. `python manage.py migrate`
6. `python manage.py runserver`, then open `/signup/`

## Next steps
- Detect unusual logins with a simple machine learning model