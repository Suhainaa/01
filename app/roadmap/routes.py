import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from flask_login import login_required, current_user
from app.ai_services import roadmap_from_designation, roadmap_from_resume
from app.resume_parser import extract_text_from_resume
from app.utils import allowed_file, save_uploaded_file

roadmap_bp = Blueprint("roadmap", __name__, url_prefix="/roadmap")


@roadmap_bp.route("/", methods=["GET", "POST"])
@login_required
def roadmap_home():
    designation_result = None
    resume_result = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "designation_based":
            designation = request.form.get("designation")
            job_description = request.form.get("job_description")
            designation_result = roadmap_from_designation(designation, job_description)

        elif action == "resume_based":
            file = request.files.get("resume_file")
            if file and file.filename and allowed_file(file.filename):
                resume_folder = os.path.join(current_app.config["UPLOAD_FOLDER"], "resumes")
                _, path = save_uploaded_file(file, resume_folder)
                text = extract_text_from_resume(path)
                resume_result = roadmap_from_resume(text)
            else:
                flash("Upload valid resume file for resume-based roadmap.", "danger")
                return redirect(url_for("roadmap.roadmap_home"))

    return render_template("roadmap.html", designation_result=designation_result, resume_result=resume_result)