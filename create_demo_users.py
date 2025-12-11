#!/usr/bin/env python
"""
Create demo users for testing.
Run with: python create_demo_users.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

users_data = [
    {'username': 'test1208', 'password': '8gyB9@XBxnamCJW'}
]

for user_data in users_data:
    username = user_data['username']
    if User.objects.filter(username=username).exists():
        print(f"✓ User '{username}' already exists")
    else:
        User.objects.create_user(**user_data)
        print(f"✓ Created user '{username}' with password 'pass123'")

print("\nDemo users ready! You can now test the API.")
