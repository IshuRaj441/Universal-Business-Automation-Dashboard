# Universal Business Automation Dashboard

## Project Overview
A comprehensive business automation platform built with Flask that provides tools for lead scraping, email automation, PDF report generation, and social media management. Features a professional dashboard interface built with TailwindCSS.

## Recent Changes
- **2024-11-13**: Initial project setup with complete automation suite
  - Created modular architecture with separate automation modules
  - Implemented Flask routes for all features
  - Built responsive UI with TailwindCSS
  - Added SQLite database with SQLAlchemy ORM
  - Integrated Google Sheets connector for lead export
  - Added demo data seeding script

## Project Architecture

### Backend Structure
- `main.py`: Flask application with all routes and API endpoints
- `models.py`: SQLAlchemy database models for all entities
- `seed_data.py`: Demo data population script
- `modules/`: Automation functionality modules
  - `scraper.py`: Web scraping with BeautifulSoup
  - `emailer.py`: SMTP email automation with AI generation
  - `pdf_generator.py`: PDF creation with ReportLab
  - `social_media.py`: Social media caption generation
  - `google_sheet.py`: Google Sheets integration wrapper
  - `scheduler.py`: Task scheduling with Python schedule library

### Frontend Structure
- `templates/base.html`: Main layout with sidebar navigation
- `templates/dashboard.html`: Statistics and activity overview
- `templates/scraper.html`: Lead scraping interface
- `templates/email.html`: Email automation interface
- `templates/pdf.html`: PDF generation interface
- `templates/social.html`: Social media posting interface
- `templates/settings.html`: Configuration and integration status

### Database Schema
- **Lead**: Stores scraped contact information
- **EmailLog**: Tracks sent emails and their status
- **PDFReport**: Records generated PDF reports
- **SocialPost**: Logs social media posts
- **ScheduledTask**: Manages scheduled automation tasks
- **ActivityLog**: General activity tracking

## Key Features

### 1. Lead Scraper
- Extracts emails, phone numbers, and names from websites
- Exports to CSV files
- Integration with Google Sheets for cloud storage
- Database storage for all scraped leads

### 2. Email Automation
- SMTP integration for email sending
- OpenAI-powered email content generation
- Email history and logging
- Support for HTML and plain text emails

### 3. PDF Generator
- Professional PDF reports with ReportLab
- AI-generated content sections
- Custom tables and formatting
- Automatic file saving in `generated_reports/`

### 4. Social Media
- AI caption generation for multiple platforms
- Platform-specific optimization (LinkedIn, Twitter, Facebook, Instagram)
- Tone customization (professional, casual, enthusiastic)
- Post simulation and logging

### 5. Google Sheets Integration
- Direct export of scraped leads
- Automatic spreadsheet creation
- Uses Replit's Google Sheets connector

### 6. Dashboard
- Real-time statistics
- Activity log monitoring
- Scheduled task overview
- Quick action shortcuts

## Configuration

### Required Secrets (Optional)
- `OPENAI_API_KEY`: For AI-powered features (email, PDF, social media)
- `SMTP_SERVER`: SMTP server address (e.g., smtp.gmail.com)
- `SMTP_PORT`: SMTP port (e.g., 587)
- `SMTP_USERNAME`: Email account username
- `SMTP_PASSWORD`: Email account password or app password

### Integrations
- **Google Sheets**: Pre-configured via Replit connector
- **OpenAI**: Optional for AI features
- **SMTP**: Optional for real email sending (currently simulated)

## Development Workflow

### Running the Application
```bash
python main.py
```
Server runs on port 5000 with hot reload enabled.

### Adding Demo Data
```bash
python seed_data.py
```
Populates database with sample leads, emails, PDFs, and activity logs.

### Project Dependencies
- Flask + Flask-SQLAlchemy (web framework + ORM)
- BeautifulSoup4 + Requests (web scraping)
- ReportLab (PDF generation)
- Schedule (task scheduling)
- OpenAI (optional, for AI features)

## User Preferences
None specified yet.

## Technical Notes

### Port Configuration
- Frontend server runs on port 5000 (bound to 0.0.0.0)
- Configured for Replit's webview output

### Database
- SQLite for development (file: `automation_dashboard.db`)
- Consider PostgreSQL for production deployment

### AI Features
- All AI features gracefully degrade if OpenAI API key not configured
- Provide template/fallback content when AI unavailable

### Email Sending
- Currently simulated for demo purposes
- SMTP code provided but commented out
- Can be enabled by setting SMTP secrets and uncommenting code

### Security
- Session secret managed via environment variables
- API keys stored in Replit Secrets
- SQL injection prevention via SQLAlchemy ORM
- No sensitive data exposed in code

## File Organization
```
/
├── modules/              # Automation modules
├── templates/            # Jinja2 templates
├── static/              # Static assets (CSS, JS, images)
├── generated_reports/   # PDF output directory
├── exports/             # CSV export directory
├── main.py             # Flask application
├── models.py           # Database models
├── seed_data.py        # Demo data script
└── README.md           # User documentation
```

## Future Enhancements
- User authentication system
- Real-time scheduler with background workers
- Advanced analytics and charts
- Webhook integrations (Slack, Discord)
- REST API for external access
- Database migrations with Alembic
- Production deployment configuration
