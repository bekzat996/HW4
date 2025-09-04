# from django import forms

# class ContactForm(forms.Form):
#     name = forms.CharField(label="Ваше имя", max_length=100)
#     email = forms.EmailField(label="Ваш email")
#     message = forms.CharField(label="Сообщение", widget=forms.Textarea)

from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.name

class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    



class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.CharField(max_length=100, default="Неизвестный автор")   # новое поле
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} (автор: {self.author})"
