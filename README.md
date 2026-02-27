# USP (United Software Platforms) - Django Admin Panel

A professional Django admin panel for managing all content and submissions for the USP landing page. This backend provides a clean, user-friendly interface for managing multilingual content, portfolio projects, services, testimonials, and contact form submissions.

## Features

- **Multilingual Content Management**: Full support for 3 languages (English, Russian, Uzbek)
- **Complete Content Models**: Hero section, Services, Projects with screenshots, Testimonials, Why USP section, CTA sections
- **Media Management**: Image uploads for logos, project covers, and screenshots
- **Admin Dashboard**: Professional Django admin interface with organized fieldsets and inlines
- **Contact Form Handling**: Track and manage contact submissions with status tracking
- **Responsive Design**: Desktop and mobile-friendly admin interface
- **SEO Ready**: Support for meta data and slug management for projects

## Project Structure

```
usp_landing_backend/
├── manage.py                 # Django management script
├── requirements.txt          # Project dependencies
├── db.sqlite3               # SQLite database (dev)
├── media/                   # User-uploaded files (images)
├── usp_cms/                 # Main project settings
│   ├── settings.py          # Django configuration
│   ├── urls.py              # URL routing
│   └── wsgi.py              # WSGI application
└── cms/                     # Content management app
    ├── models.py            # Database models
    ├── admin.py             # Admin customization
    ├── migrations/          # Database migrations
    └── ...
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- pip (Python package manager)
- Virtual environment (recommended)

### 1. Clone or Navigate to the Project

```bash
cd /Users/azamat/Development/projects/usp_landing_backend
```

### 2. Create and Activate Virtual Environment

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # On macOS/Linux
# or
venv\Scripts\activate  # On Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply Migrations

```bash
python manage.py migrate
```

### 5. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create your admin account:
- Username: (choose your admin username)
- Email: (your email)
- Password: (choose a strong password)

### 6. Run Development Server

```bash
python manage.py runserver
```

The admin panel will be available at: **http://localhost:8000/admin/**

## Admin Models Overview

### Global Settings
- **Site Settings**: Company name, phone, email, logo, footer text (singleton - only one instance)

### Navigation
- **Nav Item**: Navigation menu items with multilingual labels and ordering

### Hero Section
- **Hero Section**: Main hero banner with badge, 3-part title, subtitle, and CTA buttons
- **Hero Stats**: Statistics displayed in hero (e.g., "50+ Projects Delivered")

### Services
- **Service**: Service offerings with description, icons, and styling classes

### Portfolio
- **Project**: Portfolio projects with multilingual content, category, technologies, featured flag
- **Project Screenshot**: Screenshots for projects (managed as inline in Project admin)

### Why USP Section
- **Why Section**: "Why choose us" section with heading and content
- **Why Stats**: Statistics for why section
- **Why Feature**: Feature cards with icons and descriptions

### Testimonials
- **Testimonial**: Client testimonials with name, role, content, and star rating

### CTA Section
- **CTA Section**: Call-to-action section with badge, 3-part title, and trust indicators
- **Trust Indicator**: Trust/reassurance text blocks (e.g., "Free consultation", "No commitment")

### Miscellaneous
- **Social Link**: Social media links for footer
- **Floating Call Button**: Floating telephone button with multilingual labels
- **Contact Submission**: Submitted contact form data with status tracking

## Data Model - Multilingual Fields

All content models use simple per-field language approach:

```python
# Example model structure
class Service(models.Model):
    title_en = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200)
    title_uz = models.CharField(max_length=200)
    
    description_en = models.TextField()
    description_ru = models.TextField()
    description_uz = models.TextField()
```

When adding or editing content, you'll see fields grouped by language in the admin fieldsets.

## Admin Interface Tips

### Organizing Content
- **Order Field**: Many models have an `order` field for custom sorting. Lower numbers appear first.
- **Featured**: Projects can be marked as "featured" to appear first in the portfolio.
- **Active**: Deactivate content without deleting it using the `active` boolean field.

### Managing Projects
1. Go to **Projects** in the admin
2. Click **Add Project** (top right)
3. Fill in the project details in all three languages
4. Upload the cover image
5. Save the project
6. You can then add screenshots via the inline section below the main form

### Batch Editing
- Use list filters (left sidebar) to quickly filter by category, status, etc.
- Use search fields to find items by title or other criteria

### Singleton Models
**Site Settings** only allows one instance. If you need to edit site-wide settings, just click on "Site Settings" in the admin dashboard.

## Database

The project uses **SQLite** for development (`db.sqlite3`). This is fine for development and small deployments. For production, consider migrating to PostgreSQL or MySQL.

### Backup Your Data

```bash
# SQLite doesn't need a backup command - just copy the db.sqlite3 file
cp db.sqlite3 db.sqlite3.backup
```

## API Integration (Future)

Currently, the frontend uses hardcoded content. To integrate with the React frontend:

1. Create a Django REST API app
2. Add serialize and viewset for each model
3. Configure CORS headers

Example API endpoint structure:
```
GET /api/hero-section/
GET /api/projects/
GET /api/services/
GET /api/contact-submissions/
POST /api/contact-submissions/  # Frontend sends contact form data here
```

## Management Commands

### Create Superuser
```bash
python manage.py createsuperuser
```

### Run Tests
```bash
python manage.py test
```

### Collect Static Files
```bash
python manage.py collectstatic
```

### Make and Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## Environment Variables (Production)

Create a `.env.example` file with sensitive settings:

```
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@localhost/dbname
```

Then load it in `settings.py`:

```python
from decouple import config

DEBUG = config('DEBUG', default=True, cast=bool)
SECRET_KEY = config('SECRET_KEY')
```

## Deployment

### Using Gunicorn + Nginx

```bash
# Install Gunicorn
pip install gunicorn

# Run with Gunicorn
gunicorn usp_cms.wsgi:application --bind 0.0.0.0:8000
```

### Using Docker

1. Create a `Dockerfile`
2. Create a `docker-compose.yml`
3. Build and run

## Troubleshooting

### Port Already in Use
```bash
# Use a different port
python manage.py runserver 8001
```

### Missing Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Static Files Not Loading
```bash
python manage.py collectstatic --noinput
```

### Database Errors
```bash
# Reset database (development only!)
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser
```

## Security Notes

- Change `SECRET_KEY` in production
- Set `DEBUG = False` in production
- Use environment variables for sensitive settings
- Configure `ALLOWED_HOSTS` properly
- Use HTTPS in production
- Regularly backup your database

## Support & Documentation

- [Django Documentation](https://docs.djangoproject.com/)
- [Django Admin Documentation](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)
- [Pillow (Image Processing)](https://pillow.readthedocs.io/)

## License

Proprietary - United Software Platforms

## Contact

Email: info@usp.uz
Phone: +998 94 507 40 11
