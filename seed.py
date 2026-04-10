from app import create_app
from app.seeds import seed_platforms

app = create_app()

with app.app_context():
    seed_platforms()
    print("Seed data inserted successfully.")