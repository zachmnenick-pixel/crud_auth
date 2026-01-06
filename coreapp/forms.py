from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'my-form','placeholder': 'Введите заголовок'}),
            'content': forms.Textarea(attrs={'class': 'my-form','rows': 5,'placeholder': 'О чем вы думаете'})
        }
