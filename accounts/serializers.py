from rest_framework import serializers
from .models import User
from rest_framework_simplejwt.tokens import AccessToken


class RegisterSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ['id', 'username', 'password', 'role']
        read_only_fields = ['id', 'role']

    def create(self, validated_data):
        user = User(username=validated_data['username'])
        user.set_password(validated_data['password'])
        user.save()
        return user


class LoginSerializer(serializers.Serializer):

    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):

        username = attrs['username']
        password = attrs['password']

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            raise serializers.ValidationError(
                'Invalid username or password'
            )

        if not user.check_password(password):
            raise serializers.ValidationError(
                'Invalid username or password'
            )

        # Generate only an access token
        token = AccessToken()

        token['user_id'] = user.id
        token['username'] = user.username
        token['role'] = user.role

        return {
            'access': str(token),
            'username': user.username,
            'role': user.role
        }