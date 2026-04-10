from flask import Blueprint, render_template
from flask_login import login_required
from app.models import CompanyPrep, CodingPlatform, MCQPlatform

companies_bp = Blueprint("companies", __name__, url_prefix="/companies")


@companies_bp.route("/")
@login_required
def company_wise():
    companies = CompanyPrep.query.all()
    return render_template("company_prep.html", companies=companies)


@companies_bp.route("/coding-links")
@login_required
def coding_links():
    items = CodingPlatform.query.all()
    return render_template("coding_platforms.html", items=items)


@companies_bp.route("/mcq-links")
@login_required
def mcq_links():
    items = MCQPlatform.query.all()
    return render_template("mcq_platforms.html", items=items)