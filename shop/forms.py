# from django import forms
# from .models import Review,Campaignfrm

# class ReviewForm(forms.ModelForm):
    
#     class Meta:
#         model = Review
#         fields = ['star_count', 'comment']
        
#     def save(self, customer, product):
#         review = Review.objects.create(
#             customer=customer,
#             product=product,
#             star_count=self.cleaned_data.get('star_count'),
#             comment=self.cleaned_data.get('comment'),
#         )
#         return review
    
    
# class CampaignForm(forms.ModelForm):
#     class Meta:
#         fields = '__all__'
#         model = Campaignfrm
#         widgets = {
#             'name': forms.TextInput(attrs={'class' : 'form-control'}),
#             'last_name': forms.TextInput(attrs={'class' : 'form-control'}),
#             'mobile': forms.TextInput(attrs={'class' : 'form-control'}),
#             'mail': forms.EmailInput(attrs={'class' : 'form-control'}),
            
#         }