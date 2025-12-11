#!/usr/bin/env python
"""
List all registered users with their IDs.
Run with: python list_users.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

users = User.objects.all()

if not users.exists():
    print("No users registered.")
else:
    print("Registered Users:")
    print("-" * 50)
    for user in users:
        print(f"ID: {user.id:2d} | Username: {user.username:20s} | Email: {user.email}")
    print("-" * 50)
    print(f"Total: {users.count()} user(s)")
