# Enzama Career Website

## Overview
A professional career website built with Python Flask, showcasing Enzama's professional portfolio, experience, and contact information. The website features a clean, responsive design using Bootstrap and custom CSS.

## Project Architecture
- **Backend**: Python Flask web framework
- **Frontend**: HTML5, CSS3, Bootstrap 5.1.3
- **Templates**: Jinja2 templating with Flask
- **Styling**: Custom CSS with Bootstrap components
- **Deployment**: Gunicorn WSGI server for production

## Project Structure
```
├── main.py              # Flask application entry point
├── templates/           # HTML templates
│   ├── base.html       # Base template with navigation
│   ├── index.html      # Home page
│   ├── about.html      # About page
│   ├── experience.html # Experience page
│   └── contact.html    # Contact page
├── static/
│   └── css/
│       └── style.css   # Custom styling
├── .replit             # Replit configuration
├── .gitignore          # Python gitignore
├── pyproject.toml      # Python project configuration
├── uv.lock            # UV lock file
└── replit.md          # Project documentation
```

## Recent Changes (September 26, 2025)
- Initial project setup from GitHub import
- Installed Python 3.11 and Flask/Gunicorn dependencies
- Created complete Flask application structure
- Built responsive career website with 4 main sections:
  - Home: Hero section and overview cards
  - About: Professional summary and skills
  - Experience: Timeline of professional experience
  - Contact: Professional contact information
- Configured development workflow on port 5000
- Set up production deployment with Gunicorn
- All pages tested and working correctly

## User Preferences
- Clean, professional design aesthetic
- Bootstrap for responsive layout
- Modern color scheme with gradients
- Hover effects and smooth transitions

## Development
- **Local Development**: `python main.py` (runs on 0.0.0.0:5000)
- **Production**: Gunicorn with autoscale deployment
- **Framework**: Flask with debug mode for development

## Features
- Responsive design that works on desktop and mobile
- Professional navigation with Bootstrap navbar
- Clean typography and modern styling
- Contact information and professional summary
- Timeline-style experience section
- Hover effects and smooth animations

## Deployment Configuration
- **Target**: Autoscale (suitable for stateless websites)
- **Command**: `gunicorn --bind=0.0.0.0:5000 --reuse-port main:app`
- **Port**: 5000 (configured for Replit environment)
- **Host**: 0.0.0.0 for development, works with Replit's proxy system