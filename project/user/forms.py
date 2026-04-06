from django.forms import ModelForm
from .models import *

class user_Form(ModelForm):
    class Meta:
        model=user
        fields='__all__'


