import random
from datetime import date
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_required, current_user
from app.extensions import db
from app.models import PracticeQuestion, PracticeSession, CodingPlatform, MCQPlatform
from app.interview_engine import (
    evaluate_mcq_answers,
    evaluate_hr_answers,
    evaluate_coding_answers,
    build_overall_recommendations
)

practice_bp = Blueprint("practice", __name__, url_prefix="/practice")


def pick_unique_questions(language, question_type, count, exclude_ids=None, difficulty=None):
    if exclude_ids is None:
        exclude_ids = []

    query = PracticeQuestion.query.filter_by(
        question_type=question_type,
        language=language
    )

    if difficulty:
        query = query.filter_by(difficulty=difficulty)

    if exclude_ids:
        query = query.filter(~PracticeQuestion.id.in_(exclude_ids))

    items = query.all()

    if len(items) < count:
        query = PracticeQuestion.query.filter_by(
            question_type=question_type,
            language=language
        )
        if difficulty:
            query = query.filter_by(difficulty=difficulty)
        items = query.all()

    if not items:
        return []

    if len(items) <= count:
        random.shuffle(items)
        return items[:count]

    return random.sample(items, count)


@practice_bp.route("/platforms")
@login_required
def platforms():
    coding_platforms = CodingPlatform.query.all()
    mcq_platforms = MCQPlatform.query.all()
    return render_template("practice.html", coding_platforms=coding_platforms, mcq_platforms=mcq_platforms)


@practice_bp.route("/daily", methods=["GET", "POST"])
@login_required
def daily_practice():
    coding_platforms = CodingPlatform.query.all()
    mcq_platforms = MCQPlatform.query.all()

    if request.method == "POST":
        language = request.form.get("language")

        if not language:
            flash("Please select a language.", "danger")
            return redirect(url_for("practice.daily_practice"))

        existing = PracticeSession.query.filter_by(
            user_id=current_user.id,
            session_type="full_mock",
            language=language,
            session_date=date.today()
        ).first()

        if existing:
            flash(f"You already attended today's full practice session for {language.title()}.", "warning")
            return redirect(url_for("practice.daily_practice"))

        used_key = f"used_questions_{language}"
        used_ids = session.get(used_key, [])

        mcq_questions = pick_unique_questions(language, "mcq", 25, exclude_ids=used_ids)
        coding_easy = pick_unique_questions(language, "coding", 2, exclude_ids=used_ids, difficulty="Easy")
        coding_medium = pick_unique_questions(language, "coding", 2, exclude_ids=used_ids, difficulty="Medium")
        coding_hard = pick_unique_questions(language, "coding", 1, exclude_ids=used_ids, difficulty="Hard")
        hr_questions = pick_unique_questions(language, "hr", 10, exclude_ids=used_ids)

        coding_questions = coding_easy + coding_medium + coding_hard
        random.shuffle(coding_questions)

        all_ids = [q.id for q in mcq_questions + coding_questions + hr_questions]
        session["current_exam_question_ids"] = all_ids
        session["current_exam_language"] = language

        return render_template(
            "practice.html",
            coding_platforms=coding_platforms,
            mcq_platforms=mcq_platforms,
            exam_started=True,
            language=language,
            mcq_questions=mcq_questions,
            coding_questions=coding_questions,
            hr_questions=hr_questions
        )

    return render_template(
        "practice.html",
        coding_platforms=coding_platforms,
        mcq_platforms=mcq_platforms,
        exam_started=False
    )


@practice_bp.route("/submit-full", methods=["POST"])
@login_required
def submit_full_practice():
    language = request.form.get("language")

    mcq_ids = request.form.getlist("mcq_ids")
    coding_ids = request.form.getlist("coding_ids")
    hr_ids = request.form.getlist("hr_ids")

    mcq_questions = PracticeQuestion.query.filter(PracticeQuestion.id.in_(mcq_ids)).all() if mcq_ids else []
    coding_questions = PracticeQuestion.query.filter(PracticeQuestion.id.in_(coding_ids)).all() if coding_ids else []
    hr_questions = PracticeQuestion.query.filter(PracticeQuestion.id.in_(hr_ids)).all() if hr_ids else []

    mcq_answers = {str(q.id): request.form.get(f"answer_mcq_{q.id}", "") for q in mcq_questions}
    coding_answers = {str(q.id): request.form.get(f"answer_coding_{q.id}", "") for q in coding_questions}
    hr_answers = {str(q.id): request.form.get(f"answer_hr_{q.id}", "") for q in hr_questions}

    mcq_score, mcq_feedback = evaluate_mcq_answers(mcq_questions, mcq_answers)
    coding_score, coding_feedback = evaluate_coding_answers(coding_questions, coding_answers)
    hr_score, hr_feedback = evaluate_hr_answers(hr_questions, hr_answers)

    recommendations, overall_score = build_overall_recommendations(mcq_score, coding_score, hr_score)

    full_feedback_text = "\n".join(
        [f"MCQ: {item['question']} | Your Answer: {item['your_answer']} | Correct: {item['correct_answer']}" for item in mcq_feedback]
        + coding_feedback
        + hr_feedback
        + recommendations
    )

    practice_session = PracticeSession(
        session_type="full_mock",
        language=language,
        score=overall_score,
        total_questions=40,
        feedback=full_feedback_text,
        user_id=current_user.id,
        session_date=date.today()
    )
    db.session.add(practice_session)
    db.session.commit()

    used_key = f"used_questions_{language}"
    old_used = session.get(used_key, [])
    current_ids = session.get("current_exam_question_ids", [])
    session[used_key] = list(set(old_used + current_ids))

    session.pop("current_exam_question_ids", None)
    session.pop("current_exam_language", None)

    return render_template(
        "practice_result.html",
        language=language,
        overall_score=overall_score,
        mcq_score=mcq_score,
        coding_score=coding_score,
        hr_score=hr_score,
        recommendations=recommendations,
        mcq_feedback=mcq_feedback[:5],
        coding_feedback=coding_feedback,
        hr_feedback=hr_feedback
    )