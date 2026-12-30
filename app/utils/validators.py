import re

from email_validator import validate_email, EmailNotValidError


ALLOWED_ORGANISATION_TYPES = {
    "office",
    "school",
    "college",
    "factory",
    "firm",
}


def validate_registration_data(data):

    errors = {}

    organisation_name = data.get("organisation_name", "").strip()
    organisation_type = data.get("organisation_type", "").strip()
    full_name = data.get("full_name", "").strip()
    employee_code = data.get("employee_code", "").strip()
    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    # Organisation name
    if not 2 <= len(organisation_name) <= 150:
        errors["organisation_name"] = (
            "Organisation name must be between 2 and 150 characters."
        )

    # Organisation type
    if organisation_type not in ALLOWED_ORGANISATION_TYPES:
        errors["organisation_type"] = "Invalid organisation type."

    # Full name
    if not 2 <= len(full_name) <= 150:
        errors["full_name"] = (
            "Full name must be between 2 and 150 characters."
        )

    if any(char.isdigit() for char in full_name):
        errors["full_name"] = "Full name cannot contain numbers."

    # Employee code
    if not 1 <= len(employee_code) <= 50:
        errors["employee_code"] = (
            "Employee code must be between 1 and 50 characters."
        )

    if not re.fullmatch(r"[A-Za-z0-9_-]+", employee_code):
        errors["employee_code"] = (
            "Employee code can contain only letters, numbers, "
            "hyphens and underscores."
        )

    # Email
    if len(email) > 255:
        errors["email"] = "Email address is too long."
    else:
        try:
            validated = validate_email(
                email,
                check_deliverability=False
            )
            email = validated.normalized
        except EmailNotValidError:
            errors["email"] = "Please enter a valid email address."

    # Password
    if not 12 <= len(password) <= 128:
        errors["password"] = (
            "Password must contain between 12 and 128 characters."
        )

    return {
        "organisation_name": organisation_name,
        "organisation_type": organisation_type,
        "full_name": full_name,
        "employee_code": employee_code,
        "email": email,
        "password": password,
    }, errors
