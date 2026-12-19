from django.db import models
from django.contrib.auth.models import AbstractUser


# 1. Custom User Model
class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self):
        return self.email


# 2. Category Model
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)

    def __str__(self):
        return self.name


# 3. Event Model
class Event(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()

    price = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='events'
    )

    organizer = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE,
        related_name='organized_events'
    )

    attendees = models.ManyToManyField(
        CustomUser,
        related_name='attending_events',
        blank=True
    )

    max_capacity = models.PositiveIntegerField()

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title