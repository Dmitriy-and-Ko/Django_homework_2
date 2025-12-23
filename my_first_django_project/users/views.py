# import secrets
#
# from django.shortcuts import get_object_or_404, redirect
# from django.urls import reverse_lazy, reverse
# from django.core.mail import send_mail
# from django.views.generic import CreateView
#
# from users.forms import UserRegisterForm
# from users.models import User
#
# from my_first_django_project.my_first_django_project.settings import EMAIL_HOST_USER
#
# class UserCreateView(CreateView):
#     model = User
#     form_class = UserRegisterForm
#     template_name = 'users/user_form.html'
#     success_url = reverse_lazy('users:login')
#
#     def form_valid(self, form):
#         user = form.save()
#         user.is_active = False
#         token = secrets.token_hex(16)
#         user.token = token
#         user.save()
#         host = self.request.get_host()
#         url = f'http://{host}/users/email-confirm/{token}/'
#         send_mail(
#             subject = 'Добро пожаловать в наш сервис',
#             message = f'Спасибо, что зарегистрировались в нашем сервисе! {url}',
#             from_email=EMAIL_HOST_USER,
#             recipient_list=[user.email]
#         )
#         return super().form_valid(form)
#
# def email_verification(request, token):
#     user = get_object_or_404(User, token=token)
#     user.is_active = True
#     user.save()
#     return redirect(reverse("users:login"))


from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.core.mail import send_mail
from django.contrib.auth.forms import UserCreationForm


from users.models import User
from .forms import UserRegisterForm


class UserCreateView(FormView):
    model = User
    template_name = 'users/register.html'
    form_class = UserRegisterForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save()
        # login(self.request, user)
        self.send_welcome_email(user.email)
        return super().form_valid(form)

    def send_welcome_email(self, user_email):
        subject = 'Добро пожаловать в наш сервис'
        message = 'Спасибо, что зарегистрировались в нашем сервисе!'
        from_email = 'dimitriy.kovshov@yandex.kz'
        recipient_list = [user_email]
        send_mail(subject, message, from_email, recipient_list)