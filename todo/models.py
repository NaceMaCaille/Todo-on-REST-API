from django.db import models

class Todo(models.Model):
    description = models.TextField()
    create_time = models.DateTimeField(auto_now_add=True)
    time_update = models.DateTimeField(auto_now=True)
    category = models.ForeignKey('Category', on_delete=models.PROTECT, null=True)


class Category(models.Model):
    name = models.CharField(max_length=20, db_index=True)

    def __str__(self):
        return self. name

