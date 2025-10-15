from django.db import models

class Overlay(models.Model):
    name = models.CharField(max_length=100)
    content = models.TextField()
    position_x = models.IntegerField(default=0)
    position_y = models.IntegerField(default=0)
    width = models.IntegerField(default=100)
    height = models.IntegerField(default=100)

    def __str__(self):
        return self.name
