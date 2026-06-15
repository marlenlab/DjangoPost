from django.forms import ModelForm, Form
from django import forms
from post.models import Post


class PostForm(Form):
    title = forms.CharField(max_length=200)
    content = forms.CharField(widget=forms.Textarea, min_length=50)
    rate = forms.IntegerField()
    image = forms.ImageField(required=False)


    def clean_title(self):
        title = self.cleaned_data.get("title")

        if not title:
            return title

        bad_words = ["bad", "spam", "test"]

        for word in bad_words:
            if word in title.lower():
                raise forms.ValidationError("Плохое слово в заголовке")

        return title


class PostModelForm(ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'rate', 'image']

    def clean_title(self):
        title = self.cleaned_data.get("title")

        if not title:
            return title

        bad_words = ["bad", "spam", "test"]

        for word in bad_words:
            if word in title.lower():
                raise forms.ValidationError("Плохое слово в заголовке")

        return title


class PostEdit(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "rate", "image"]
