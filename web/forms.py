from django import forms
from .models import ContactForm

class ContactFormGet(forms.ModelForm):
    class Meta:
        model = ContactForm
        fields = ['name','phone','email','subject','message']