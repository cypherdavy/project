from django import forms
from .models import *
class AccountForm(forms.ModelForm):
    class Meta:
        model = Account    
        fields = '__all__'
class FirForm(forms.ModelForm):
    class Meta:
        model = Fir    
        fields = '__all__'
class UploadForm(forms.ModelForm):
    class Meta:
        model = Upload    
        fields = '__all__'
class PoliceForm(forms.ModelForm):
    class Meta:
        model = Police    
        fields = '__all__'