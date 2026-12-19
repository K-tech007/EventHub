from rest_framework import serializers
from .models import Event, Category, CustomUser


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class EventSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(
        source='category.name',
        read_only=True
    )

    organizer_email = serializers.EmailField(
        source='organizer.email',
        read_only=True
    )

    attendees = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=CustomUser.objects.all(),
        required=False
    )

    class Meta:
        model = Event
        fields = '__all__'