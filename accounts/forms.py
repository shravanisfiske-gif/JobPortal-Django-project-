from django.contrib.auth.forms import UserChangeForm
from .models import CustomUser


class CustomCreationForm(UserChangeForm):
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role']