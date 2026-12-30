
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import Organisation, User, Person, Membership
from app.utils.validators import validate_registration_data


auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":

        # Validate and clean submitted registration data
        data, errors = validate_registration_data(request.form)

        if errors:
            for error in errors.values():
                flash(error, "danger")

            return redirect(url_for("auth.register"))

        try:
            # Create organisation
            organisation = Organisation(
                name=data["organisation_name"],
                organisation_type=data["organisation_type"]
            )

            db.session.add(organisation)
            db.session.flush()

            # Create user account
            user = User(email=data["email"])
            user.set_password(data["password"])

            db.session.add(user)
            db.session.flush()

            # Create corresponding person record
            person = Person(
                organisation_id=organisation.id,
                employee_code=data["employee_code"],
                full_name=data["full_name"]
            )

            db.session.add(person)
            db.session.flush()

            # Assign organisation owner role
            membership = Membership(
                organisation_id=organisation.id,
                user_id=user.id,
                person_id=person.id,
                role="owner"
            )

            db.session.add(membership)

            # Commit all records together
            db.session.commit()

            login_user(user)

            flash("Organisation registered successfully.", "success")
            return redirect(url_for("home"))

        except IntegrityError:
            db.session.rollback()

            flash(
                "Registration could not be completed. "
                "The email may already be registered.",
                "danger"
            )

            return redirect(url_for("auth.register"))

        except Exception:
            db.session.rollback()
            raise

    return render_template("auth/register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        user = User.query.filter_by(email=email).first()

        if user and user.is_active and user.check_password(password):

            login_user(user, remember=False)
            return redirect(url_for("home"))

        flash("Invalid email or password.", "danger")

    return render_template("auth/login.html")


@auth.route("/logout", methods=["POST"])
@login_required
def logout():

    logout_user()
    flash("You have been logged out.", "success")

    return redirect(url_for("auth.login"))
