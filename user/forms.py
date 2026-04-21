# from django import forms 
# from .models import Customer, CustomerInfo,ResetPassword
# from django.contrib.auth.models import User
# from django.core.exceptions import ValidationError
# import re


# password_pattern = re.compile(r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$')



# class RegisterForm(forms.Form):
#     first_name = forms.CharField(widget=forms.TextInput(attrs={'class' : 'form-control '}))
#     last_name = forms.CharField(widget=forms.TextInput(attrs={'class' : 'form-control '}))
#     email = forms.EmailField(widget=forms.EmailInput(attrs = {'class' : 'form-control'}))
#     username = forms.CharField(widget=forms.TextInput(attrs={'class' : 'form-control '}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={'class' : 'form-control'}))
#     password_again = forms.CharField(widget=forms.PasswordInput(attrs={'class' : 'form-control'}))
    
    
#     def clean_username(self):
#         username = self.cleaned_data['username']
#         if User.objects.filter(username=username).exists():
#             raise ValidationError("Bu istfidaçi adı mövcuddur.")
#         return username
    
    
#     def clean_password(self):
#         password = self.cleaned_data.get('password')
#         if password and not password_pattern.match(password):
#             raise ValidationError("Şifrə ən az 1 hərf, 1 rəqəm və ümumilikdə 8 xarakterdən ibarət olmalıdır.")
#         return password
    

#     def clean_password_again(self):
#         password = self.cleaned_data.get('password')
#         password_again = self.cleaned_data.get('password_again')

#         if password and password_again and password != password_again:
#             raise ValidationError("Şifrələr uyğun deyil.")
#         return password_again
    
    
    

#     def save(self):
#         first_name = self.cleaned_data['first_name']
#         last_name = self.cleaned_data['last_name']
#         email = self.cleaned_data['email']
#         username = self.cleaned_data['username']
#         password = self.cleaned_data['password']

#         user = User.objects.create_user(
#             first_name = first_name,
#             last_name = last_name,
#             email = email,
#             username = username,
#             password = password,
#         )
#         customer = Customer.objects.create(user=user)

#         return customer
    




# class PasswordResetForm(forms.Form):
#     token = forms.CharField(widget=forms.HiddenInput())
#     username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
#     password_again = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))

#     def clean(self):
#         cleaned_data = super().clean()
#         token = cleaned_data['token']
#         username = cleaned_data['username']
#         password = cleaned_data['password']
#         password_again = cleaned_data['password_again']
#         rp = ResetPassword.objects.filter(token=token).first()
#         user = User.objects.filter(username=username).first()
#         if not user:
#             raise forms.ValidationError('Bu istifadəçi mövcud deyil.')
#         if not rp or rp.user != user:
#             raise forms.ValidationError('Proses uğursuzdur.')   
#         if password and password_again and password != password_again:
#             raise forms.ValidationError('Şifrələr eyni deyil.')
#         return cleaned_data

#     def save(self):
#         cleaned_data = self.cleaned_data
#         username = cleaned_data['username']
#         password = cleaned_data['password']
#         user = User.objects.get(username=username)
#         user.set_password(password)
#         user.save()
#         rp = ResetPassword.objects.get(token=cleaned_data['token'])
#         rp.used = True
#         rp.save()
#         return user
        




# # class LoginForm(forms.Form):
# #     username = forms.CharField(widget=forms.TextInput(attrs={'class' : 'form-control '}))
# #     password = forms.CharField(widget= forms.PasswordInput(attrs={'class' : 'form-control '})))
# #     remember_me = forms.BooleanField(required=False,
# #         initial=True,
# #         widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))