# 🚀 Universal Business Automation Dashboard

A comprehensive Flask-based business automation platform with lead scraping, email automation, PDF generation, social media posting, and Google Sheets integration. Built with Python, Flask, and TailwindCSS for a professional, production-ready experience.

> **📌 Implementation Status**: This dashboard provides a fully functional demonstration platform. Some features (email sending, social media posting) are currently simulated for ease of use without external API credentials. See the Configuration section to enable full production features.

## ✨ Features

### 1. **Lead Scraper Module**
- Scrape websites for contact information (names, emails, phone numbers)
- Export leads to CSV files
- Integration with Google Sheets for cloud storage
- View and manage all scraped leads in a clean table interface

### 2. **Email Automation**
- Send emails via SMTP
- AI-powered email generation using OpenAI GPT
- Email history tracking and logging
- Support for both manual and AI-generated content

### 3. **PDF Report Generator**
- Create professional PDF reports with ReportLab
- AI-generated content sections
- Custom tables and formatted text
- Automatic file saving and download capability

### 4. **Social Media Automation**
- AI-powered caption generation for LinkedIn, Twitter, Facebook, and Instagram
- Platform-specific optimization
- Customizable tone (professional, casual, enthusiastic)
- Post history tracking with timestamps

### 5. **Google Sheets Integration**
- Export scraped leads directly to Google Sheets
- Automatic spreadsheet creation
- Real-time data synchronization

### 6. **Task Scheduler**
- Schedule automation tasks (hourly, daily, weekly)
- Background task execution
- Task management dashboard

### 7. **Professional Dashboard**
- Real-time statistics overview
- Recent activity logs
- Scheduled task monitoring
- Quick action shortcuts

## 🏗️ Project Structure

```
.
├── main.py                      # Flask application & routes
├── models.py                    # SQLAlchemy database models
├── seed_data.py                 # Demo data for testing
├── modules/                     # Automation modules
│   ├── scraper.py              # Web scraping functionality
│   ├── emailer.py              # Email automation
│   ├── pdf_generator.py        # PDF report creation
│   ├── social_media.py         # Social media captions
│   ├── google_sheet.py         # Google Sheets integration
│   └── scheduler.py            # Task scheduling
├── templates/                   # HTML templates
│   ├── base.html               # Base layout
│   ├── dashboard.html          # Main dashboard
│   ├── scraper.html            # Lead scraper page
│   ├── email.html              # Email automation page
│   ├── pdf.html                # PDF generator page
│   ├── social.html             # Social media page
│   └── settings.html           # Settings & configuration
├── static/                      # Static assets
├── generated_reports/           # Generated PDF files
├── exports/                     # CSV export files
└── automation_dashboard.db      # SQLite database

```

## 🚀 Quick Start

### 1. **Installation**

The project is already set up on Replit with all dependencies installed:
- Flask
- Flask-SQLAlchemy
- BeautifulSoup4
- Requests
- ReportLab
- Schedule
- OpenAI (optional)

### 2. **Running the Application**

Simply click the **Run** button in Replit, or use:

```bash
python main.py
```

The application will start on `http://0.0.0.0:5000`

### 3. **Demo Data**

To populate the database with sample data for testing:

```bash
python seed_data.py
```

This adds:
- 5 sample leads
- 3 email logs
- 3 PDF reports
- 3 social media posts
- 5 activity logs

## ⚙️ Configuration

### OpenAI API (Optional - For AI Features)

1. Get your API key from [OpenAI Platform](https://platform.openai.com/api-keys)
2. In Replit, go to **Secrets** (🔒 icon in sidebar)
3. Add a new secret:
   - Key: `OPENAI_API_KEY`
   - Value: Your OpenAI API key
4. Restart the application

**AI features available with OpenAI:**
- AI email generation
- AI PDF content creation
- AI social media captions

### SMTP Email (Optional - For Real Email Sending)

To enable actual email sending (currently simulated):

1. Add the following secrets in Replit:
   - `SMTP_SERVER` (e.g., `smtp.gmail.com`)
   - `SMTP_PORT` (e.g., `587`)
   - `SMTP_USERNAME` (your email)
   - `SMTP_PASSWORD` (your app password)

2. Uncomment the SMTP code in `modules/emailer.py` (line 53-61)

**For Gmail:**
- Enable 2-factor authentication
- Create an [App Password](https://myaccount.google.com/apppasswords)
- Use the app password instead of your regular password

### Google Sheets Integration

Google Sheets integration is already configured through Replit's connector. Simply use the export feature in the Lead Scraper page.

## 📖 Usage Guide

### Dashboard
- View statistics: total leads, emails sent, PDFs generated, social posts
- Monitor recent activities
- Access quick action shortcuts
- Check scheduled tasks

### Lead Scraper
1. Navigate to **Lead Scraper** from the sidebar
2. Enter a website URL
3. Click **Scrape Leads**
4. View results in the table below
5. Export to CSV or Google Sheets

### Email Automation
1. Navigate to **Email Automation**
2. Option A - Manual:
   - Fill in recipient, subject, and message
   - Click **Send Email**
3. Option B - AI-Generated:
   - Enter what the email should be about
   - Click **Generate with AI**
   - Review and send

### PDF Generator
1. Navigate to **PDF Generator**
2. Enter report title and summary
3. Optionally generate AI content for a specific topic
4. Click **Generate PDF**
5. Download from the table below

### Social Media
1. Navigate to **Social Media**
2. Select platform (LinkedIn, Twitter, Facebook, Instagram)
3. Option A - Manual: Write your caption
4. Option B - AI-Generated:
   - Enter topic
   - Select tone
   - Click **Generate Caption**
5. Click **Simulate Post**

### Settings
- View integration status
- Check configuration instructions
- Monitor system information

## 🛠️ Technology Stack

- **Backend**: Python 3.11, Flask
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, TailwindCSS (CDN), Vanilla JavaScript
- **PDF Generation**: ReportLab
- **Web Scraping**: BeautifulSoup4, Requests
- **AI**: OpenAI GPT-3.5 Turbo (optional)
- **Task Scheduling**: Python Schedule library
- **Integration**: Google Sheets API (via Replit connector)

## 📊 Database Schema

### Tables:
- **Lead**: Scraped contact information
- **EmailLog**: Email sending history
- **PDFReport**: Generated PDF records
- **SocialPost**: Social media post logs
- **ScheduledTask**: Scheduled automation tasks
- **ActivityLog**: General activity tracking

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Professional Theme**: Blue color scheme with clean typography
- **Interactive Elements**: Real-time feedback, loading states
- **Icon System**: Font Awesome icons throughout
- **Navigation**: Sidebar navigation with active state indicators

## 🔒 Security Notes

**Current Implementation:**
- Session secrets stored in environment variables
- SMTP credentials managed through Replit Secrets
- API keys never exposed in code
- SQL injection prevention via SQLAlchemy ORM
- SSRF protection with DNS resolution validation and redirect checking

**Known Limitations (Development/Demo Environment):**
- DNS rebinding attacks are not fully mitigated (theoretical risk in time-of-check-time-of-use scenarios)
- For production deployment with untrusted user input, implement additional controls:
  - Network-level egress filtering
  - Dedicated scraping infrastructure with isolated networks
  - Rate limiting and monitoring
  - Consider using a scraping service instead of direct requests

**Recommendation:** This dashboard is designed for demonstration and trusted internal use. For production deployments accepting arbitrary URLs from untrusted users, additional security hardening is recommended.

## 📝 Development Tips

### Adding New Features

1. **New Module**: Create in `/modules/` directory
2. **Database Model**: Add to `models.py`
3. **Route**: Add to `main.py`
4. **Template**: Create in `/templates/`
5. **Test**: Add demo data in `seed_data.py`

### Customization

- **Colors**: Modify TailwindCSS classes in templates
- **Layouts**: Edit `templates/base.html`
- **Modules**: Extend functionality in `/modules/`
- **Database**: Add migrations as needed

## 🐛 Troubleshooting

### Server won't start
- Check if port 5000 is available
- Verify all dependencies are installed
- Check console logs for errors

### AI features not working
- Ensure `OPENAI_API_KEY` is set in Replit Secrets
- Check API key validity
- Verify OpenAI account has credits

### Email sending fails
- Verify SMTP configuration
- Check firewall/network settings
- For Gmail, ensure app password is used

### Database errors
- Delete `automation_dashboard.db` and restart
- Run `seed_data.py` to repopulate

## 📈 Future Enhancements

- User authentication and multi-user support
- Real-time task scheduler with cron expressions
- Advanced analytics and data visualization
- Webhook integrations (Slack, Discord)
- REST API for external integrations
- Docker containerization
- Production-ready deployment configuration

## 🤝 Contributing

This is a starter template. Feel free to:
- Add new automation modules
- Enhance existing features
- Improve UI/UX
- Optimize performance
- Add tests

## 📄 License

MIT License - Feel free to use this project for personal or commercial purposes.

## 💡 Tips for Beginners

1. Start with the demo data to understand features
2. Test each module individually
3. Configure one integration at a time
4. Review the code comments for learning
5. Experiment with customizations

## 🎯 Production Deployment

For production use:

1. **Database**: Consider PostgreSQL instead of SQLite
2. **Web Server**: Use Gunicorn or uWSGI
3. **Security**: Enable HTTPS, update SECRET_KEY
4. **Monitoring**: Add logging and error tracking
5. **Scaling**: Consider Redis for caching

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review code comments and docstrings
3. Test with demo data first
4. Verify all configurations

---

**Built with ❤️ using Flask, Python, and TailwindCSS**

*Ready to automate your business? Click Run and get started!*
