from django import forms
import re
import unicodedata
from .models import Review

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
    'bitches',
    'bastards',
    'pussy',
    'cunt',
]


class ContactForm(forms.Form):

    SUBJECT_CHOICES = (
        ('support', 'Support'),
        ('criticism', 'Criticism'),
        ('question', 'Question'),
    )

    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True)

    subject = forms.ChoiceField(
        choices=SUBJECT_CHOICES
    )

    message = forms.CharField(
        widget=forms.Textarea,
        required=True
    )

    def clean_phone(self):
        phone = self.cleaned_data['phone']

        if not phone.isnumeric():
            raise forms.ValidationError(
                'Please write the correct number.'
            )

        return phone

    def clean_message(self):
        message = self.cleaned_data['message']

        normalized = unicodedata.normalize(
            'NFKC', message
        ).lower()

        pattern = r'(?<!\w)(?:' + '|'.join(
            re.escape(word) for word in BAD_WORDS
        ) + r')(?!\w)'

        if re.search(pattern, normalized):
            raise forms.ValidationError(
                'Your message contains inappropriate language!'
            )

        return message


class ReviewForm(forms.ModelForm):

    class Meta:
        model = Review
        fields = ["rating", "comment"]

        widgets = {
            "rating": forms.Select(
                choices=[
                    (5, "★★★★★ - Excellent"),
                    (4, "★★★★☆ - Very Good"),
                    (3, "★★★☆☆ - Good"),
                    (2, "★★☆☆☆ - Fair"),
                    (1, "★☆☆☆☆ - Poor"),
                ],
                attrs={
                    "class": "form-select",
                }
            ),

            "comment": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Share your experience...",
                    "rows": 4,
                    "maxlength": 1000,
                }
            ),
        }
