"""
Seed database with demo data for testing
"""
from main import app, db
from models import Lead, EmailLog, PDFReport, SocialPost, ActivityLog
from datetime import datetime, timedelta
import random

def seed_database():
    """Add demo data to the database"""
    with app.app_context():
        # Clear existing data (optional)
        print("Clearing existing data...")
        db.session.query(Lead).delete()
        db.session.query(EmailLog).delete()
        db.session.query(PDFReport).delete()
        db.session.query(SocialPost).delete()
        db.session.query(ActivityLog).delete()
        
        # Add sample leads
        print("Adding sample leads...")
        leads_data = [
            {"name": "John Smith", "email": "john.smith@example.com", "phone": "+1-555-0101", "source_url": "https://example.com"},
            {"name": "Sarah Johnson", "email": "sarah.j@business.com", "phone": "+1-555-0102", "source_url": "https://business.com"},
            {"name": "Michael Brown", "email": "m.brown@startup.io", "phone": "+1-555-0103", "source_url": "https://startup.io"},
            {"name": "Emily Davis", "email": "emily.davis@tech.com", "phone": "+1-555-0104", "source_url": "https://tech.com"},
            {"name": "David Wilson", "email": "d.wilson@corp.net", "phone": "+1-555-0105", "source_url": "https://corp.net"},
        ]
        
        for i, lead_data in enumerate(leads_data):
            lead = Lead(**lead_data)
            lead.created_at = datetime.utcnow() - timedelta(days=random.randint(1, 30))
            db.session.add(lead)
        
        # Add sample emails
        print("Adding sample emails...")
        emails_data = [
            {"recipient": "client@example.com", "subject": "Follow-up on our meeting", "message": "Thank you for meeting with us yesterday...", "status": "sent"},
            {"recipient": "partner@business.com", "subject": "Partnership proposal", "message": "We would like to propose a partnership...", "status": "sent", "ai_generated": True},
            {"recipient": "prospect@startup.io", "subject": "Introduction to our services", "message": "I wanted to reach out to introduce our company...", "status": "simulated"},
        ]
        
        for i, email_data in enumerate(emails_data):
            email = EmailLog(**email_data)
            email.sent_at = datetime.utcnow() - timedelta(days=random.randint(1, 15))
            db.session.add(email)
        
        # Add sample PDFs
        print("Adding sample PDFs...")
        pdfs_data = [
            {"title": "Q4 Business Report", "filename": "report_q4_2024.pdf", "summary": "Quarterly business performance analysis and insights", "ai_generated": True},
            {"title": "Monthly Sales Report", "filename": "sales_report_nov.pdf", "summary": "November sales performance and metrics", "ai_generated": False},
            {"title": "Client Proposal", "filename": "proposal_client_xyz.pdf", "summary": "Business proposal for Client XYZ", "ai_generated": True},
        ]
        
        for i, pdf_data in enumerate(pdfs_data):
            pdf = PDFReport(**pdf_data)
            pdf.created_at = datetime.utcnow() - timedelta(days=random.randint(1, 20))
            db.session.add(pdf)
        
        # Add sample social posts
        print("Adding sample social posts...")
        posts_data = [
            {"platform": "LinkedIn", "caption": "Excited to announce our new product launch! 🚀 #Innovation #Tech", "status": "simulated", "ai_generated": True},
            {"platform": "Twitter", "caption": "Just wrapped up an amazing conference! Great insights on the future of business automation 💡", "status": "simulated", "ai_generated": False},
            {"platform": "LinkedIn", "caption": "Thrilled to share that we've reached 10,000 customers! Thank you for your trust. #Milestone", "status": "simulated", "ai_generated": True},
        ]
        
        for i, post_data in enumerate(posts_data):
            post = SocialPost(**post_data)
            post.posted_at = datetime.utcnow() - timedelta(days=random.randint(1, 10))
            db.session.add(post)
        
        # Add sample activity logs
        print("Adding sample activity logs...")
        activities_data = [
            {"activity_type": "Lead Scraping", "description": "Scraped 5 leads from example.com", "status": "success"},
            {"activity_type": "Email Sent", "description": "Sent email to client@example.com", "status": "sent"},
            {"activity_type": "PDF Generated", "description": "Generated PDF: Q4 Business Report", "status": "success"},
            {"activity_type": "Social Media Post", "description": "Posted to LinkedIn", "status": "simulated"},
            {"activity_type": "Google Sheets Export", "description": "Exported 5 leads to Google Sheets", "status": "success"},
        ]
        
        for i, activity_data in enumerate(activities_data):
            activity = ActivityLog(**activity_data)
            activity.created_at = datetime.utcnow() - timedelta(hours=random.randint(1, 48))
            db.session.add(activity)
        
        # Commit all changes
        db.session.commit()
        print("✅ Demo data added successfully!")
        print(f"   - {len(leads_data)} leads")
        print(f"   - {len(emails_data)} emails")
        print(f"   - {len(pdfs_data)} PDFs")
        print(f"   - {len(posts_data)} social posts")
        print(f"   - {len(activities_data)} activity logs")

if __name__ == '__main__':
    seed_database()
