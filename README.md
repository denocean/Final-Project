# Construction Manager

A production-ready Django 4+ Construction Project Management and Contractual Claims System.

## Features
- Custom user model with secure role-based access (Admin, Project Manager, Contractor, Engineer)
- Modular apps: accounts, projects, events, variations, claims, documents, dashboard
- Relational database design (PostgreSQL recommended, SQLite fallback)
- Full CRUD, validation, and workflow enforcement
- Secure document management (PDF/DOCX only)
- Dashboard with Chart.js visualizations
- Search, filtering, and reporting
- Custom error pages (403, 404, 500)
- Unit tests for models, permissions, and workflows
- Production-ready settings (Whitenoise, env vars, static/media config)

## Setup
1. Clone the repo and install dependencies:
   ```sh
   pip install -r requirements.txt
   ```
2. Create a `.env` file with:
   ```env
   DJANGO_SECRET_KEY=your-secret-key
   DJANGO_DEBUG=False
   DJANGO_ALLOWED_HOSTS=yourdomain.com
   DB_ENGINE=django.db.backends.postgresql
   DB_NAME=your_db_name
   DB_USER=your_db_user
   DB_PASSWORD=your_db_password
   DB_HOST=your_db_host
   DB_PORT=5432
   ```
3. Run migrations:
   ```sh
   python manage.py migrate
   ```
4. Create a superuser:
   ```sh
   python manage.py createsuperuser
   ```
5. Collect static files:
   ```sh
   python manage.py collectstatic
   ```
6. Run the server:
   ```sh
   python manage.py runserver
   ```

## Deployment
- Ready for Render, Railway, or any cloud platform supporting Django and PostgreSQL
- Use Whitenoise for static file serving
- Set `DJANGO_DEBUG=False` and configure allowed hosts

## Testing
Run unit tests:
```sh
python manage.py test
```

## Documentation
- See code comments and docstrings for details
- Each app is modular and follows Django best practices

## License
MIT
