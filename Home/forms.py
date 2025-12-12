from django import forms
from .models import signupModel

class signupform(forms.ModelForm):
    class Meta:
        model=signupModel
        fields='__all__'
class loginform(forms.ModelForm):
    class Meta:
        model=signupModel
        fields=['Email','Password']
