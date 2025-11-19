from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=200)
    completed = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)  # NEW FIELD
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']  # sort by drag order

