from application import application, db
from application.models import Data

with application.app_context():
    db.create_all()

print("DB created.")
