from django import forms
from app.models import *

class departmentForm(forms.ModelForm):
    class Meta:
        model = DepartmentModel
        fields = '__all__'

class infomodelform(forms.ModelForm):
    class Meta:
        model= infomodel
        fields= '__all__'