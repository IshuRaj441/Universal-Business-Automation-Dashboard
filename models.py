"""
Database models for the Universal Business Automation Dashboard
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Lead(db.Model):
    """Store scraped leads from websites"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200))
    email = db.Column(db.String(200))
    phone = db.Column(db.String(50))
    source_url = db.Column(db.String(500))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'source_url': self.source_url,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class EmailLog(db.Model):
    """Store email sending history"""
    id = db.Column(db.Integer, primary_key=True)
    recipient = db.Column(db.String(200))
    subject = db.Column(db.String(300))
    message = db.Column(db.Text)
    ai_generated = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(50))
    sent_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'recipient': self.recipient,
            'subject': self.subject,
            'message': self.message[:100] + '...' if len(self.message) > 100 else self.message,
            'ai_generated': self.ai_generated,
            'status': self.status,
            'sent_at': self.sent_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class PDFReport(db.Model):
    """Store generated PDF reports"""
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300))
    filename = db.Column(db.String(300))
    summary = db.Column(db.Text)
    ai_generated = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'filename': self.filename,
            'summary': self.summary[:100] + '...' if len(self.summary) > 100 else self.summary,
            'ai_generated': self.ai_generated,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class SocialPost(db.Model):
    """Store social media posts"""
    id = db.Column(db.Integer, primary_key=True)
    platform = db.Column(db.String(50))
    caption = db.Column(db.Text)
    ai_generated = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(50))
    posted_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'platform': self.platform,
            'caption': self.caption[:100] + '...' if len(self.caption) > 100 else self.caption,
            'ai_generated': self.ai_generated,
            'status': self.status,
            'posted_at': self.posted_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class ScheduledTask(db.Model):
    """Store scheduled automation tasks"""
    id = db.Column(db.Integer, primary_key=True)
    task_type = db.Column(db.String(100))
    task_name = db.Column(db.String(200))
    interval = db.Column(db.String(50))
    parameters = db.Column(db.Text)
    is_active = db.Column(db.Boolean, default=True)
    last_run = db.Column(db.DateTime)
    next_run = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'task_type': self.task_type,
            'task_name': self.task_name,
            'interval': self.interval,
            'is_active': self.is_active,
            'last_run': self.last_run.strftime('%Y-%m-%d %H:%M:%S') if self.last_run else 'Never',
            'next_run': self.next_run.strftime('%Y-%m-%d %H:%M:%S') if self.next_run else 'Not scheduled',
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

class ActivityLog(db.Model):
    """Store general activity logs"""
    id = db.Column(db.Integer, primary_key=True)
    activity_type = db.Column(db.String(100))
    description = db.Column(db.Text)
    status = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'activity_type': self.activity_type,
            'description': self.description,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }
