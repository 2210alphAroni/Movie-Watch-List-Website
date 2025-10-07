from django.db import models
from django.contrib.auth.models import User

class Watchlist(models.Model):
    title = models.CharField(max_length=255)
    year = models.CharField(max_length=10, blank=True)
    poster = models.URLField(blank=True)
    watched = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({'Watched' if self.watched else 'Unwatched'})"
    

class WatchListinfo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    year = models.CharField(max_length=10, blank=True, null=True)
    poster = models.URLField(blank=True, null=True)
    watched = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.user.username})"
