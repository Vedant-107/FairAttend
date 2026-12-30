from datetime import datetime, timezone

from app.extensions import db


class Person(db.Model):
    __tablename__ = "people"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    organisation_id = db.Column(
        db.Integer,
        db.ForeignKey("organisations.id"),
        nullable=False,
        index=True
    )

    employee_code = db.Column(
        db.String(50),
        nullable=False
    )

    full_name = db.Column(
        db.String(150),
        nullable=False
    )

    department = db.Column(
        db.String(100),
        nullable=True
    )

    designation = db.Column(
        db.String(100),
        nullable=True
    )

    phone = db.Column(
        db.String(20),
        nullable=True
    )

    joining_date = db.Column(
        db.Date,
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default="active"
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    organisation = db.relationship(
        "Organisation",
        back_populates="people"
    )

    memberships = db.relationship(
        "Membership",
        back_populates="person"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "organisation_id",
            "employee_code",
            name="uq_person_org_employee_code"
        ),
    )

    def __repr__(self):
        return f"<Person {self.employee_code}: {self.full_name}>"