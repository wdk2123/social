from rest_framework import serializers
from .models import Like

class LikeSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    user_id = serializers.ReadOnlyField(source='user.id')

    class Meta:
        model = Like
        fields = [
            'id',
            'user',
            'user_id',
            'post',
            'created_at',
        ]

    def validate(self, attrs):
        request = self.context['request']
        post = attrs.get('post')

        if not post:
            raise serializers.ValidationError({"post": "This field is required."})

        if Like.objects.filter(user=request.user, post=post).exists():
            raise serializers.ValidationError("You have already liked this post.")

        return attrs