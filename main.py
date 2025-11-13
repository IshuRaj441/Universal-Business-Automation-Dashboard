"""
Universal Business Automation Dashboard
Main Flask application
"""
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, send_file
from models import db, Lead, EmailLog, PDFReport, SocialPost, ScheduledTask, ActivityLog
from modules.scraper import LeadScraper
from modules.emailer import EmailAutomation
from modules.pdf_generator import PDFGenerator
from modules.social_media import SocialMediaAutomation
from modules.google_sheet import GoogleSheetIntegration
from modules.scheduler import TaskScheduler
from datetime import datetime
import os
import json

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///automation_dashboard.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize database
db.init_app(app)

# Initialize modules
scraper = LeadScraper()
emailer = EmailAutomation()
pdf_gen = PDFGenerator()
social_media = SocialMediaAutomation()
google_sheets = GoogleSheetIntegration()
scheduler = TaskScheduler()

# Initialize OpenAI client if API key is available
openai_client = None
try:
    import openai
    api_key = os.getenv('OPENAI_API_KEY')
    if api_key:
        openai_client = openai.OpenAI(api_key=api_key)
except ImportError:
    pass

# Create tables
with app.app_context():
    db.create_all()
    print("Database tables created successfully!")

@app.route('/')
def index():
    """Dashboard home page"""
    # Get statistics
    total_leads = Lead.query.count()
    total_emails = EmailLog.query.count()
    total_pdfs = PDFReport.query.count()
    total_posts = SocialPost.query.count()
    
    # Get recent activities
    recent_activities = ActivityLog.query.order_by(ActivityLog.created_at.desc()).limit(10).all()
    
    # Get scheduled tasks
    scheduled_tasks = ScheduledTask.query.filter_by(is_active=True).all()
    
    return render_template('dashboard.html',
                         total_leads=total_leads,
                         total_emails=total_emails,
                         total_pdfs=total_pdfs,
                         total_posts=total_posts,
                         recent_activities=recent_activities,
                         scheduled_tasks=scheduled_tasks)

@app.route('/scraper', methods=['GET', 'POST'])
def scraper_page():
    """Lead scraper page"""
    if request.method == 'POST':
        url = request.form.get('url', '').strip()
        
        # Validate input
        if not url:
            return jsonify({
                'success': False,
                'message': 'URL is required'
            }), 400
        
        try:
            # Scrape the URL
            leads = scraper.scrape_url(url)
            
            # Save to database
            for lead_data in leads:
                lead = Lead(
                    name=lead_data.get('name'),
                    email=lead_data.get('email'),
                    phone=lead_data.get('phone'),
                    source_url=lead_data.get('source_url')
                )
                db.session.add(lead)
            
            db.session.commit()
            
            # Log activity
            activity = ActivityLog(
                activity_type='Lead Scraping',
                description=f'Scraped {len(leads)} leads from {url}',
                status='success'
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'message': f'Successfully scraped {len(leads)} leads',
                'leads': leads
            })
            
        except ValueError as e:
            # URL validation error
            activity = ActivityLog(
                activity_type='Lead Scraping',
                description=f'Failed to scrape {url}: {str(e)}',
                status='failed'
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify({
                'success': False,
                'message': str(e)
            }), 400
            
        except Exception as e:
            # Log failed attempt
            activity = ActivityLog(
                activity_type='Lead Scraping',
                description=f'Error scraping {url}: {str(e)}',
                status='failed'
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify({
                'success': False,
                'message': f'Error scraping website: {str(e)}'
            }), 500
    
    # GET request - show all leads
    leads = Lead.query.order_by(Lead.created_at.desc()).all()
    return render_template('scraper.html', leads=leads)

@app.route('/export-leads-csv')
def export_leads_csv():
    """Export leads to CSV"""
    leads = Lead.query.all()
    lead_dicts = [lead.to_dict() for lead in leads]
    
    filepath = scraper.export_to_csv(lead_dicts)
    
    return send_file(filepath, as_attachment=True)

@app.route('/export-leads-sheets', methods=['POST'])
def export_leads_sheets():
    """Export leads to Google Sheets"""
    leads = Lead.query.all()
    lead_dicts = [lead.to_dict() for lead in leads]
    
    result = google_sheets.export_leads_to_sheet(lead_dicts)
    
    # Log activity
    activity = ActivityLog(
        activity_type='Google Sheets Export',
        description=f'Exported {len(leads)} leads to Google Sheets',
        status='success' if result['success'] else 'failed'
    )
    db.session.add(activity)
    db.session.commit()
    
    return jsonify(result)

@app.route('/email', methods=['GET', 'POST'])
def email_page():
    """Email automation page"""
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'generate':
            # Generate AI email
            prompt = request.form.get('prompt')
            content = emailer.generate_ai_email(prompt, openai_client)
            
            return jsonify({
                'success': True,
                'content': content
            })
        
        elif action == 'send':
            recipient = request.form.get('recipient')
            subject = request.form.get('subject')
            message = request.form.get('message')
            ai_generated = request.form.get('ai_generated') == 'true'
            
            result = emailer.send_email(recipient, subject, message)
            
            # Log to database
            email_log = EmailLog(
                recipient=recipient,
                subject=subject,
                message=message,
                ai_generated=ai_generated,
                status=result['status']
            )
            db.session.add(email_log)
            
            # Log activity
            activity = ActivityLog(
                activity_type='Email Sent',
                description=f'Email sent to {recipient}',
                status=result['status']
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify(result)
    
    # GET request - show email history
    emails = EmailLog.query.order_by(EmailLog.sent_at.desc()).all()
    return render_template('email.html', emails=emails)

@app.route('/pdf', methods=['GET', 'POST'])
def pdf_page():
    """PDF generator page"""
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'generate_content':
            topic = request.form.get('topic')
            content = pdf_gen.generate_ai_content(topic, openai_client)
            
            return jsonify({
                'success': True,
                'content': content
            })
        
        elif action == 'create':
            title = request.form.get('title')
            summary = request.form.get('summary')
            ai_section = request.form.get('ai_section')
            
            # Parse table data if provided
            table_data = None
            table_json = request.form.get('table_data')
            if table_json:
                try:
                    table_data = json.loads(table_json)
                except:
                    pass
            
            filepath = pdf_gen.create_report(title, summary, table_data, ai_section)
            filename = os.path.basename(filepath)
            
            # Log to database
            pdf_report = PDFReport(
                title=title,
                filename=filename,
                summary=summary,
                ai_generated=bool(ai_section)
            )
            db.session.add(pdf_report)
            
            # Log activity
            activity = ActivityLog(
                activity_type='PDF Generated',
                description=f'Generated PDF: {title}',
                status='success'
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'PDF generated successfully',
                'filename': filename,
                'filepath': filepath
            })
    
    # GET request - show PDF history
    pdfs = PDFReport.query.order_by(PDFReport.created_at.desc()).all()
    return render_template('pdf.html', pdfs=pdfs)

@app.route('/download-pdf/<filename>')
def download_pdf(filename):
    """Download a generated PDF"""
    filepath = os.path.join('generated_reports', filename)
    return send_file(filepath, as_attachment=True)

@app.route('/social', methods=['GET', 'POST'])
def social_page():
    """Social media automation page"""
    if request.method == 'POST':
        action = request.form.get('action')
        
        if action == 'generate':
            topic = request.form.get('topic')
            platform = request.form.get('platform', 'LinkedIn')
            tone = request.form.get('tone', 'professional')
            
            caption = social_media.generate_caption(topic, platform, openai_client, tone)
            
            return jsonify({
                'success': True,
                'caption': caption
            })
        
        elif action == 'post':
            platform = request.form.get('platform')
            caption = request.form.get('caption')
            ai_generated = request.form.get('ai_generated') == 'true'
            
            result = social_media.simulate_post(platform, caption)
            
            # Log to database
            post = SocialPost(
                platform=platform,
                caption=caption,
                ai_generated=ai_generated,
                status='simulated'
            )
            db.session.add(post)
            
            # Log activity
            activity = ActivityLog(
                activity_type='Social Media Post',
                description=f'Posted to {platform}',
                status='simulated'
            )
            db.session.add(activity)
            db.session.commit()
            
            return jsonify(result)
    
    # GET request - show post history
    posts = SocialPost.query.order_by(SocialPost.posted_at.desc()).all()
    return render_template('social.html', posts=posts)

@app.route('/settings')
def settings_page():
    """Settings and configuration page"""
    # Check integration status
    openai_configured = bool(os.getenv('OPENAI_API_KEY'))
    smtp_configured = bool(os.getenv('SMTP_USERNAME') and os.getenv('SMTP_PASSWORD'))
    sheets_status = google_sheets.get_integration_status()
    
    return render_template('settings.html',
                         openai_configured=openai_configured,
                         smtp_configured=smtp_configured,
                         sheets_configured=sheets_status['configured'])

@app.route('/api/stats')
def api_stats():
    """API endpoint for dashboard statistics"""
    return jsonify({
        'total_leads': Lead.query.count(),
        'total_emails': EmailLog.query.count(),
        'total_pdfs': PDFReport.query.count(),
        'total_posts': SocialPost.query.count(),
        'active_tasks': ScheduledTask.query.filter_by(is_active=True).count()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
