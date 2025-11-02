from rest_framework import serializers
from django.contrib.auth.models import User
from .models import *

class RegisterSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(required=True)
    role = serializers.ChoiceField(choices=[('organizer', 'Organizer'), ('user', 'Normal User')], required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'full_name', 'role']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        full_name = validated_data.pop('full_name')
        role = validated_data.pop('role')
        user = User.objects.create_user(**validated_data)
        UserProfile.objects.create(user=user, full_name=full_name, role=role)
        return user
    

class EventSerializer(serializers.ModelSerializer):
    organizer = serializers.ReadOnlyField(source="organizer.username")

    class Meta:
        model = Event
        fields = "__all__"


class RSVPSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    event=serializers.ReadOnlyField(source="event.title")
    
    class Meta:
        model = RSVP
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.ReadOnlyField(source='user.username')
    event=serializers.ReadOnlyField(source="event.title")
    
    class Meta:
        model = Review
        fields = '__all__'
