def evaluate_mcq_answers(questions, user_answers):
    correct = 0
    feedback = []

    for q in questions:
        chosen = user_answers.get(str(q.id), "").strip().lower()
        correct_ans = (q.correct_answer or "").strip().lower()
        is_correct = chosen == correct_ans

        if is_correct:
            correct += 1

        feedback.append({
            "question": q.question,
            "your_answer": user_answers.get(str(q.id), ""),
            "correct_answer": q.correct_answer,
            "explanation": q.explanation,
            "is_correct": is_correct
        })

    score = round((correct / len(questions)) * 100, 2) if questions else 0
    return score, feedback


def evaluate_hr_answers(questions, answers_dict):
    total = len(questions)
    points = 0
    improvement = []

    for q in questions:
        ans = answers_dict.get(str(q.id), "").strip()
        wc = len(ans.split())

        if wc >= 20:
            points += 1
        else:
            improvement.append(
                f"HR answer too short for: '{q.question}'. Add more clarity, structure, and examples."
            )

        if ans and ("project" in ans.lower() or "example" in ans.lower() or "experience" in ans.lower()):
            points += 0.2
        else:
            improvement.append(
                f"Try adding project/example-based points for: '{q.question}'."
            )

    raw_score = (points / total) * 100 if total else 0
    score = round(min(raw_score, 100), 2)

    if score < 50:
        improvement.append("Improve communication, confidence, sentence structure, and role-specific examples.")
    elif score < 75:
        improvement.append("Good effort. Improve with STAR method and stronger technical examples.")
    else:
        improvement.append("Good HR performance. Refine clarity, confidence, and impact-based answers.")

    return score, improvement


def evaluate_coding_answers(questions, answers_dict):
    total = len(questions)
    score_points = 0
    feedback = []

    for q in questions:
        ans = answers_dict.get(str(q.id), "").strip()

        if not ans:
            feedback.append(f"No answer provided for coding question: '{q.question}'.")
            continue

        local_points = 0

        if len(ans.splitlines()) >= 3:
            local_points += 0.4
        if "for" in ans or "while" in ans or "if" in ans:
            local_points += 0.3
        if "def " in ans or "public static" in ans or "int main" in ans:
            local_points += 0.2
        if "return" in ans or "printf" in ans or "System.out.println" in ans:
            local_points += 0.1

        local_points = min(local_points, 1.0)
        score_points += local_points

        if local_points < 0.5:
            feedback.append(
                f"Improve logic and syntax for coding question: '{q.question}'. Add complete steps and edge-case handling."
            )
        elif local_points < 0.8:
            feedback.append(
                f"Decent attempt for: '{q.question}'. Improve optimization, syntax correctness, and explanation."
            )
        else:
            feedback.append(
                f"Good attempt for: '{q.question}'. Try improving time complexity and code readability."
            )

    score = round((score_points / total) * 100, 2) if total else 0
    return score, feedback


def build_overall_recommendations(mcq_score, coding_score, hr_score):
    recs = []

    if mcq_score < 60:
        recs.append("Revise core subjects daily: OOPs, DBMS, OS, CN, SQL, aptitude, and programming basics.")
    elif mcq_score < 80:
        recs.append("MCQ performance is average. Practice more technical quizzes and placement mock tests.")
    else:
        recs.append("MCQ section is strong. Maintain consistency with daily revision and timed mock tests.")

    if coding_score < 60:
        recs.append("Improve coding with daily problem solving on arrays, strings, loops, functions, recursion, and basic DSA.")
    elif coding_score < 80:
        recs.append("Coding is moderate. Focus on time complexity, clean syntax, and more medium-level problems.")
    else:
        recs.append("Coding performance is good. Push towards harder interview problems and optimization techniques.")

    if hr_score < 60:
        recs.append("Work on self-introduction, confidence, communication, project explanation, and HR storytelling.")
    elif hr_score < 80:
        recs.append("HR answers are decent. Add better structure using STAR method and stronger examples.")
    else:
        recs.append("HR section is good. Improve polish, confidence, and company-specific alignment.")

    avg = round((mcq_score + coding_score + hr_score) / 3, 2)

    if avg < 60:
        recs.append("Overall recommendation: spend 2 hours daily on fundamentals, 1 hour on coding, and 30 minutes on interview speaking.")
    elif avg < 80:
        recs.append("Overall recommendation: continue mock practice, improve weak areas, and tailor preparation to job roles.")
    else:
        recs.append("Overall recommendation: you are on a strong path. Focus on advanced mock interviews and company-specific preparation.")

    return recs, avg