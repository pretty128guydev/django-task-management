from rest_framework import serializers
from .models import Task, Comment
from django.contrib.auth import get_user_model

User = get_user_model()


class UserShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email')


class CommentSerializer(serializers.ModelSerializer):
    author = UserShortSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ('id', 'task', 'author', 'text', 'created_at')
        read_only_fields = ('id', 'author', 'created_at')


class TaskSerializer(serializers.ModelSerializer):
    created_by = UserShortSerializer(read_only=True)
    assigned_to = UserShortSerializer(read_only=True)
    assigned_to_id = serializers.PrimaryKeyRelatedField(write_only=True, source='assigned_to', queryset=User.objects.all(), required=False, allow_null=True)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = ('id', 'title', 'description', 'created_by', 'assigned_to', 'assigned_to_id', 'is_completed', 'created_at', 'updated_at', 'comments')
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at', 'comments')
