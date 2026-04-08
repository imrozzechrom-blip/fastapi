from django.db import models

class BaseClass(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class UserModel(BaseClass):
    name = models.CharField(max_length=100, null=True)
    email = models.CharField(max_length=100, null=True)
    password = models.CharField(max_length=100, null=True)

    def __str__(self):
        return self.name

class TodoList(BaseClass):
    title = models.CharField(null=True)
    task = models.TextField(null=True)
    is_completed = models.BooleanField(default=False)
    user = models.ForeignKey(UserModel, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.user.name} - {self.title}"

