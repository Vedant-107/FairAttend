from app import create_app
from app.extensions import db
from app.models import Organisation, User, Person, Membership


def test_core_models():
    app = create_app()

    # Use a temporary in-memory database
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite://"

    with app.app_context():
        db.create_all()

        try:
            # 1. Create organisation
            organisation = Organisation(
                name="FairAttend Test Office",
                organisation_type="office"
            )

            db.session.add(organisation)
            db.session.flush()

            # 2. Create user account
            user = User(
                email="test@fairattend.local"
            )
            user.set_password("TestPassword123")

            db.session.add(user)
            db.session.flush()

            # 3. Create person
            person = Person(
                organisation_id=organisation.id,
                employee_code="EMP001",
                full_name="Test Employee",
                department="Engineering",
                designation="Developer"
            )

            db.session.add(person)
            db.session.flush()

            # 4. Create membership
            membership = Membership(
                organisation_id=organisation.id,
                user_id=user.id,
                person_id=person.id,
                role="employee"
            )

            db.session.add(membership)
            db.session.commit()

            # 5. Verify relationships
            assert membership.organisation.name == "FairAttend Test Office"
            assert membership.user.email == "test@fairattend.local"
            assert membership.person.full_name == "Test Employee"

            # 6. Verify password hashing
            assert user.check_password("TestPassword123")
            assert not user.check_password("WrongPassword")

            assert user.password_hash != "TestPassword123"

            print("Organisation creation: SUCCESS")
            print("User creation: SUCCESS")
            print("Password hashing: SUCCESS")
            print("Person creation: SUCCESS")
            print("Membership creation: SUCCESS")
            print("Relationship verification: SUCCESS")
            print("Integration test: PASSED")

        finally:
            db.session.remove()
            db.drop_all()


if __name__ == "__main__":
    test_core_models()