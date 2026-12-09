import re
from django import forms
import unicodedata
# from .models import ContactMessage
BAD_WORDS = [
    'fuck',
    'fucker',
    'fuckers',
    'shit',
    'ass',
    'bitch',
    'bastard',
    'fucks',
    'shits',
    'ass',
    'bitches',
    'bastards',
    'pussy',
    'cunt'
]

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


    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if phone:
            if not phone.isnumeric():
                raise forms.ValidationError('Please Write The Correct Number')
            else:
                return phone


    def clean_message(self):
        message = self.cleaned_data['message']

        # Normalize text
        normalized = unicodedata.normalize('NFKC', message).lower()

        # Detect blocked words
        pattern = r'(?<!\w)(?:' + '|'.join(
            re.escape(word) for word in BAD_WORDS
        ) + r')(?!\w)'

        if re.search(pattern, normalized):
            raise forms.ValidationError(
                'Your message contains inappropriate language!'
            )

        return message