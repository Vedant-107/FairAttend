from datetime import datetime, timezone

from app.extensions import db


class Membership(db.Model):
    __tablename__ = "memberships"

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

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=True,
        index=True
    )

    person_id = db.Column(
        db.Integer,
        db.ForeignKey("people.id"),
        nullable=False,
        index=True
    )

    role = db.Column(
        db.String(30),
        nullable=False,
        default="employee"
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
        back_populates="memberships"
    )

    user = db.relationship(
        "User",
        back_populates="memberships"
    )

    person = db.relationship(
        "Person",
        back_populates="memberships"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "organisation_id",
            "person_id",
            name="uq_membership_org_person"
        ),
    )

    def __repr__(self):
        return f"<Membership {self.person_id}: {self.role}>"