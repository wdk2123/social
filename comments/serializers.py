from rest_framework import serializers
from .models import Comment

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    author_id = serializers.ReadOnlyField(source='author.id')

    class Meta:
        model = Comment
        fields = [
            'id',
            'author',
            'author_id',
            'post',
            'content',
            'created_at',
            'updated_at',
        ]