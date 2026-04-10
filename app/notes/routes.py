import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app, send_from_directory
from flask_login import login_required, current_user
from app.extensions import db
from app.models import Note
from app.utils import allowed_file, save_uploaded_file

notes_bp = Blueprint("notes", __name__, url_prefix="/notes")


@notes_bp.route("/", methods=["GET", "POST"])
@login_required
def notes_home():
    if request.method == "POST":
        title = request.form.get("title")
        category = request.form.get("category")
        file = request.files.get("file")

        if not file or file.filename == "":
            flash("Please choose a file.", "danger")
            return redirect(url_for("notes.notes_home"))

        if not allowed_file(file.filename):
            flash("Only PDF, DOCX, TXT allowed.", "danger")
            return redirect(url_for("notes.notes_home"))

        notes_folder = os.path.join(current_app.config["UPLOAD_FOLDER"], "notes")
        filename, _ = save_uploaded_file(file, notes_folder)

        note = Note(title=title, category=category, filename=filename, user_id=current_user.id)
        db.session.add(note)
        db.session.commit()

        flash("Note uploaded successfully.", "success")
        return redirect(url_for("notes.notes_home"))

    notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.uploaded_at.desc()).all()
    return render_template("notes.html", notes=notes)


@notes_bp.route("/view/<int:note_id>")
@login_required
def view_note(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    notes_folder = os.path.join(current_app.config["UPLOAD_FOLDER"], "notes")
    return send_from_directory(notes_folder, note.filename)