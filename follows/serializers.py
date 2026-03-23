from rest_framework import serializers
from .models import Follow

class FollowSerializer(serializers.ModelSerializer):
    follower = serializers.ReadOnlyField(source='follower.username')
    follower_id = serializers.ReadOnlyField(source='follower.id')
    following_username = serializers.ReadOnlyField(source='following.username')

    class Meta:
        model = Follow
        fields = [
            'id',
            'follower',
            'follower_id',
            'following',
            'following_username',
            'created_at',
        ]

    def validate(self, attrs):
        request = self.context['request']
        following_user = attrs.get('following')

        if not following_user:
            raise serializers.ValidationError({"following": "This field is required."})

        if request.user == following_user:
            raise serializers.ValidationError("You cannot follow yourself.")

        if Follow.objects.filter(follower=request.user, following=following_user).exists():
            raise serializers.ValidationError("You are already following this user.")

        return attrs