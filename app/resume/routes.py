import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Resume
from app.utils import allowed_file, save_uploaded_file
from app.resume_parser import extract_text_from_resume
from app.scoring import calculate_ats_score, resume_recommendations

resume_bp = Blueprint("resume", __name__, url_prefix="/resume")


@resume_bp.route("/builder", methods=["GET", "POST"])
@login_required
def builder():
    latest_resume = Resume.query.filter_by(user_id=current_user.id).order_by(Resume.created_at.desc()).first()

    if request.method == "POST":
        file = request.files.get("resume_file")

        if not file or file.filename == "":
            flash("Please upload a resume file.", "danger")
            return redirect(url_for("resume.builder"))

        if not allowed_file(file.filename):
            flash("Only PDF, DOCX, TXT allowed.", "danger")
            return redirect(url_for("resume.builder"))

        resume_folder = os.path.join(current_app.config["UPLOAD_FOLDER"], "resumes")
        filename, path = save_uploaded_file(file, resume_folder)

        extracted_text = extract_text_from_resume(path)
        ats_score = calculate_ats_score(extracted_text)
        recommendations = resume_recommendations(extracted_text, ats_score)

        resume = Resume(
            filename=filename,
            extracted_text=extracted_text,
            ats_score=ats_score,
            recommendations="\n".join(recommendations),
            user_id=current_user.id
        )
        db.session.add(resume)
        db.session.commit()

        flash("Resume analyzed successfully.", "success")
        return redirect(url_for("resume.builder"))

    return render_template("resume_builder.html", latest_resume=latest_resume)