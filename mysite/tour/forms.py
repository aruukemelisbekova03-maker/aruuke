from django import forms
from .models import Photo
from .models import Review

class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ['title',
                  'description',
                  'image']



class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['tour_name', 'organizer', 'date', 'review_text']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'review_text': forms.Textarea(attrs={'rows': 4}),
        }