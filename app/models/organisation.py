
from datetime import datetime, timezone

from app.extensions import db


class Organisation(db.Model):
    __tablename__ = "organisations"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(150),
        nullable=False
    )

    organisation_type = db.Column(
        db.String(50),
        nullable=False,
        default="office"
    )

    timezone = db.Column(
        db.String(50),
        nullable=False,
        default="Asia/Kolkata"
    )

    is_active = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    # Relationships
    memberships = db.relationship(
        "Membership",
        back_populates="organisation"
    )

    people = db.relationship(
        "Person",
        back_populates="organisation"
    )

    def __repr__(self):
        return f"<Organisation {self.name}>"
