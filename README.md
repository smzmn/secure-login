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

## Anomaly detection demo
`ml_demo.py` trains an Isolation Forest on synthetic login data
(hour, new IP, new device, failed attempts).

Run it with `python ml_demo.py`.

| Group | Flagged as suspicious |
|---|---|
| Normal users | 5.4% |
| VPN users | 13.2% |
| Attackers | 99.8% |

## Limitations
- All data is synthetic, so these are not real-world results.
- The simulated attackers are very different from normal users.
- The model is not connected to the website yet.

## Next steps
- Use real login records from the site
- Test more realistic attackers
- Compare other models