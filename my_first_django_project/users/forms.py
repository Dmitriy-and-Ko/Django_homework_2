# from django import forms
# from django.contrib.auth.forms import UserCreationForm
# from users.models import User
#
#
# class UserRegisterForm(UserCreationForm):
#     class Meta:
#         model = User
#         fields = ("email", "password1", "password2")
#
#     FORBIDDEN_WORDS = [
#         "казино", "криптовалюта", "крипта", "биржа",
#         "дешево", "бесплатно", "обман", "полиция", "радар"
#     ]

from django import forms
from django.contrib.auth.forms import UserCreationForm
from users.models import User


class UserRegisterForm(UserCreationForm):
    FORBIDDEN_WORDS = [
        "казино", "криптовалюта", "крипта", "биржа",
        "дешево", "бесплатно", "обман", "полиция", "радар"
    ]

    class Meta:
        model = User
        fields = ("email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data.get("email").lower()

        for word in self.FORBIDDEN_WORDS:
            if word in email:
                raise forms.ValidationError(
                    "Email содержит запрещённые слова."
                )

        return email
