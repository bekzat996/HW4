from django import forms
from .models import Contact

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = ["name", "email", "message"]
        labels = {
            "name": "Ваше имя",
            "email": "Ваш email",
            "message": "Сообщение",
        }
        widgets = {
            "message": forms.Textarea,
        }


from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "author"]

    # Кастомная валидация для title
    def clean_title(self):
        title = self.cleaned_data.get("title")
        if len(title) < 5:
            raise forms.ValidationError("Заголовок должен быть не менее 5 символов.")
        return title
