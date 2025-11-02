from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    ROLE_CHOICES = [
        ('organizer', 'Organizer'),
        ('user', 'Normal User'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    bio = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=100, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"


class Event(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=200)
    organizer=models.ForeignKey(User,on_delete=models.CASCADE,related_name="organized_events")
    location=models.CharField(max_length=100)
    start_time=models.DateTimeField()
    end_time=models.DateTimeField()
    is_public=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateField(auto_now=True)
    invited_users=models.ManyToManyField(User,blank=True)

    def __str__(self):
        return f"{self.title}-{self.organizer.username}"
    

class RSVP(models.Model):

    STATUS_CHOICES=[
        ('Going', 'Going'),
        ('Maybe', 'Maybe'),
        ('Not Going', 'Not Going'),
    ]
    event=models.ForeignKey(Event,on_delete=models.CASCADE,related_name="rsvps")
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name="resvps")
    status=models.CharField(max_length=20,choices=STATUS_CHOICES)

    

    def __str__(self):
        return f"{self.user.username} - {self.event.title} ({self.status})"
    

class Review(models.Model):

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveIntegerField()  
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=('event','user')

    def __str__(self):
        return f"Review by {self.user.username} for {self.event.title}"