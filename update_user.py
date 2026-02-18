import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

def update_profile():
    try:
        user = User.objects.get(username='admin')
        user.first_name = 'Ilaria'
        user.last_name = 'Diliberto'
        user.email = 'ilaria.diliberto@example.com'
        user.save()
        print(f"Updated profile for user '{user.username}': {user.first_name} {user.last_name}")
    except User.DoesNotExist:
        print("User 'admin' not found. Please run populate_db.py first.")

if __name__ == '__main__':
    update_profile()
