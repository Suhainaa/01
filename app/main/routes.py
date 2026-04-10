from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Note, Resume, PracticeSession, CodingPlatform, MCQPlatform, CompanyPrep

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    notes_count = Note.query.filter_by(user_id=current_user.id).count()
    resume_count = Resume.query.filter_by(user_id=current_user.id).count()
    sessions = PracticeSession.query.filter_by(user_id=current_user.id).order_by(PracticeSession.created_at.desc()).limit(5).all()
    coding_count = CodingPlatform.query.count()
    mcq_count = MCQPlatform.query.count()
    company_count = CompanyPrep.query.count()

    return render_template(
        "dashboard.html",
        notes_count=notes_count,
        resume_count=resume_count,
        sessions=sessions,
        coding_count=coding_count,
        mcq_count=mcq_count,
        company_count=company_count
    )