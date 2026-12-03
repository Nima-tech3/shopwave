from django import forms
# from .models import ContactMessage

class ContactForm(forms.Form):
    SUBJECT_CHOICES=(
        ('support', 'Support'),
        ('criticism', 'Criticism'),
        ('question', 'Question'),
    )
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True)
    subject = forms.ChoiceField(choices=SUBJECT_CHOICES)
    message = forms.CharField(widget=forms.Textarea) 


