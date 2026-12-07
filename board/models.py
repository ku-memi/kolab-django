from django.db import models
from django.contrib.auth.models import User
from django_ckeditor_5.fields import CKEditor5Field

class Notice(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = CKEditor5Field('내용', config_name='default')

    photo = models.ImageField(upload_to='notice/photos/', blank=True, null=True)
    file = models.FileField(upload_to='notice/files/', blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_important = models.BooleanField(default=False)

    class Meta:
        ordering = ['-is_important', '-id']

    def __str__(self):
        return f"{self.id}. {self.title}"

class Column(models.Model):
    title = models.CharField(max_length=200)
    url = models.URLField(blank=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_important = models.BooleanField(default=False)

    class Meta:
        ordering = ['-is_important', '-id']


    def __str__(self):
        return f"{self.id}. {self.title}"



class Qna(models.Model):
    author = models.CharField(max_length=30)
    title = models.CharField(max_length=200)
    content = models.TextField(max_length=5000)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_public = models.BooleanField(default=True)

    class Meta:
        ordering = ['-id']
        verbose_name = 'Q&A'
        verbose_name_plural = 'Q&A'

    def __str__(self):
        return f"{self.id}. {self.title}"


class QnaComment(models.Model):
    qna = models.ForeignKey(
        Qna,
        on_delete=models.CASCADE,
        related_name='comments'
    )

    author = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    content = models.TextField(max_length=3000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at', 'id']

    def __str__(self):
        return self.content[:30]
