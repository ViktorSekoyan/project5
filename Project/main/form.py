from django import forms
from .models import Indexform,Contactform,ContactIndexform

class Indexformform(forms.ModelForm):
    class Meta:
        model = Indexform
        fields = ['name','email']

class Contactformform(forms.ModelForm):
    class Meta:
        model = Contactform
        fields = ['name','email','message']

class ContactIndexformform(forms.ModelForm):
    class Meta:
        model = ContactIndexform
        fields = ['cname','cemail']