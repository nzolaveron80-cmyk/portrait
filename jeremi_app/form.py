

from django import forms

from jeremi_app.models import Utilisateur


class Create_user(forms.ModelForm):
    
    class Meta:
        model = Utilisateur
        fields = ['name','text','portrait','client']