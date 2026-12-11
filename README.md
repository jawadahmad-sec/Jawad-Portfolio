# Jawad Ahmad - Cybersecurity Portfolio

A modern, dark-themed Django portfolio website for a freelance Linux & Cybersecurity Engineer. Built with Django 6.1.4 and Tailwind CSS (CDN), featuring smooth animations, responsive design, and an admin panel for easy content management.

## 🎯 Features

- **Modern Dark Theme** — Custom CSS variables with cyan/emerald accent (#00d4aa)
- **Glitch Text Effect** — Animated glitch animation on the name in hero section
- **Typing Animation** — Rotating role titles with typewriter effect
- **Pulsing Badge** — "Open to Internship" badge with animated dot
- **Responsive Navigation** — Mobile hamburger menu with smooth animations
- **Smooth Scroll** — Anchor link navigation with active link highlighting
- **Card-Based Layout** — Consistent card components with hover effects
- **Admin Panel** — Full Django admin for managing all content
- **Media Uploads** — Profile image, CV/Resume, certification images

## 📁 Project Structure

```
portfolio_project/
├── portfolio_project/          # Django project settings
│   ├── settings.py            # Main settings (with media config)
│   └── urls.py                # Root URL configuration
├── core/                       # Main app
│   ├── models.py              # Profile, Certification, Project, ResearchInterest
│   ├── admin.py               # Admin configurations
│   ├── views.py               # Homepage view
│   ├── urls.py                # App URLs
│   ├── templatetags/
│   │   └── custom_filters.py  # Custom template filters (split, trim)
│   └── templates/
│       ├── base.html          # Base template with all CSS/JS
│       └── home.html          # Homepage template
├── media/                      # User uploads (created at runtime)
│   ├── profile/               # Profile images
│   ├── certifications/        # Certification badge images
│   └── cv/                    # CV/Resume files
└── db.sqlite3                 # SQLite database
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# Clone/navigate to project
cd portfolio_project

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install dependencies
pip install django pillow

# Run migrations
python manage.py migrate

# Create superuser (run once)
python manage.py createsuperuser
# Username: Jawad-Ahmad
# Email: jawad.secops@proton.me
# Password: jawad123

# Start development server
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the portfolio and `http://127.0.0.1:8000/admin/` for the admin panel.

## 🎨 Design System

### Colors (CSS Variables)
```css
--bg: #050505;           /* Primary background */
--bg-secondary: #0a0a0a; /* Section backgrounds */
--fg: #e8e8e8;           /* Primary text */
--muted: #6b6b6b;        /* Muted text */
--accent: #00d4aa;       /* Primary accent (cyan-teal) */
--card: #0f0f0f;         /* Card backgrounds */
--border: #1f1f1f;       /* Border color */
--border-hover: #2a2a2a; /* Hover border */
```

### Typography
- **Headings:** Space Grotesk (400-700)
- **Body:** Inter (300-700)

### Animations
- Glitch effect on hero name (keyframes)
- Typing animation with cursor blink
- Pulsing badge dots
- Card hover transitions (transform + shadow)
- Skill tag hover (color shift)
- Mobile menu slide in/out

## 📦 Models

### Profile (Singleton)
Single instance holding portfolio owner info:
- `name` — Full name
- `title` — Professional title
- `bio` — Professional bio
- `email` — Contact email
- `profile_image` — Hero section photo
- `cv_file` — Resume for download
- `github_url` — GitHub profile link
- `linkedin_url` — LinkedIn profile link

### Certification
- `title` — Certification name
- `issuer` — Issuing organization
- `date_earned` — Date
- `image` — Badge image
- `verification_url` — Credly/verification link

### Project
- `title` — Project name
- `description` — Description
- `tech_stack` — Comma-separated technologies
- `github_link` — Repository URL
- `live_demo_url` — Live demo URL
- `date` — Completion date
- `is_fyp` — Mark as Final Year Project
- `status` — Current status text

### ResearchInterest
- `title` — Interest title
- `order` — Display order

## 🛠️ Admin Panel

Access at `/admin/` with superuser credentials. All models registered with:
- Search fields
- List filters
- Custom ordering (ResearchInterest by `order`)

## 📱 Responsive Breakpoints
- Mobile: < 768px (hamburger menu)
- Tablet: 768px - 1024px
- Desktop: > 1024px

## ♿ Accessibility
- Semantic HTML5
- Focus-visible outlines
- ARIA labels on interactive elements
- Reduced motion support (`prefers-reduced-motion`)
- Alt text on all images
- Color contrast ratios

## 🔧 Customization

### Adding Content
1. Log into `/admin/`
2. Add/Edit Profile (only one exists)
3. Add Certifications with images
4. Add Projects (mark one as FYP)
5. Add Research Interests with order numbers

### Changing Colors
Edit CSS variables in `base.html` `:root` block:
```css
:root {
    --accent: #your-color;
    --bg: #your-bg;
    /* ... */
}
```

### Adding Sections
1. Add model if data-driven
2. Update `views.py` to fetch data
3. Add section to `home.html`
4. Add nav link in `base.html`

## 📄 License

MIT License — Feel free to use as a template for your own portfolio.

## 👤 Author

**Jawad Ahmad**  
Freelance Linux & Cybersecurity Engineer  
Fiverr: @Jawad_SecOps  
GitHub: [jawadahmad-sec](https://github.com/jawadahmad-sec)  
LinkedIn: [jawad-ahmad-sec](https://linkedin.com/in/jawad-ahmad-sec)  
Email: jawad.secops@proton.me