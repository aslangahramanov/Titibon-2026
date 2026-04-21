# from django import forms
# from .models import Contact,Application

# class ContactForm(forms.ModelForm):
#     class Meta:
#         fields = '__all__'
#         model = Contact
#         widgets = {
#             'name': forms.TextInput(attrs={'class' : 'form-control'}),
#             'email': forms.EmailInput(attrs={'class' : 'form-control'}),
#             'subject': forms.TextInput(attrs={'class' : 'form-control'}),
#             'mobile': forms.TextInput(attrs={'class' : 'form-control', 'value': '+994 '}),
#             'message': forms.Textarea(attrs={'class' : 'form-control','rows': '8'}),
            
#         }


# class ApplicationForm(forms.ModelForm):
#     class Meta:
#         fields = '__all__'
#         model = Application
#         widgets = {
#             'name': forms.TextInput(attrs={'class' : 'form-control'}),
#             'last_name': forms.TextInput(attrs={'class' : 'form-control'}),
#             'mobile': forms.TextInput(attrs={'class' : 'form-control'}),
#             'mail': forms.EmailInput(attrs={'class' : 'form-control'}),
#             'file': forms.FileInput(attrs={'class' : 'form-control'}),
            
#         }

