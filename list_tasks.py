#!/usr/bin/env python
"""
List all tasks with basic info. Use --details to show comments for each task.
Run: python list_tasks.py [--details]
"""
import os
import django
import argparse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'taskmanager.settings')
django.setup()

from tasks.models import Task

parser = argparse.ArgumentParser(description='List tasks')
parser.add_argument('--details', '-d', action='store_true', help='Show comments for each task')
args = parser.parse_args()

qs = Task.objects.all().order_by('-created_at')
if not qs.exists():
    print('No tasks found.')
    raise SystemExit(0)

print('Tasks:')
print('-' * 100)
for t in qs:
    assigned = f"{t.assigned_to.id}({t.assigned_to.username})" if t.assigned_to else 'None'
    print(f"ID: {t.id:3d} | Title: {t.title:30.30s} | Assigned: {assigned:20s} | Created_by: {t.created_by.username:15s} | Completed: {t.is_completed} | Comments: {t.comments.count()} | Created: {t.created_at}")
    if args.details and t.comments.exists():
        print('  Comments:')
        for c in t.comments.all().order_by('created_at'):
            print(f"    - [{c.id}] {c.author.username}: {c.text}")
    print('-' * 100)

print(f'Total: {qs.count()} task(s)')
