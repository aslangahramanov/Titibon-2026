from django.contrib import admin



from .models import (
    Customer,
    CustomerInfo,
    Wishlist,
    Bascet,
    # Compare,
    CustomerBonus,
    # ResetPassword,
    # ProductSubscribe,
)




@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    # readonly_fields = ['user','ad', 'soyad','email', 'father_name', 'birth_date', 'gender', 'created']
    list_display = [ 'user','email', 'created'] 
    search_fields = ['user','email']

    # def get_context(self, request, *args, **kwargs):
    #     # Get the user's preferred language or use the default language
    #     user_language = request.user.language if request.user.is_authenticated else 'en'

    #     # Activate the user's preferred language
    #     activate(user_language)

    #     context = super().get_context(request, *args, **kwargs)
    #     return context



@admin.register(Bascet)
class BascetAdmin(admin.ModelAdmin):
    # readonly_fields = ['customer','product','quantity','size','color', 'campaign_price', 'is_campaign', 'created', 'updated']
    list_display = ['customer', 'created']


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    # readonly_fields = ['customer','product','created', 'updated']
    list_display = ['customer', 'created']

# @admin.register(Compare)
# class CompareAdmin(admin.ModelAdmin):
#     readonly_fields = ['created', 'updated']


@admin.register(CustomerBonus)
class CustomerBonusAdmin(admin.ModelAdmin):
    # readonly_fields = ['customer', 'bonus']
    list_display = ['customer', 'bonus']
    search_fields = ['customer'] 


@admin.register(CustomerInfo)
class CustomerInfoAdmin(admin.ModelAdmin):
    # readonly_fields = ['customer', 'phone','country','city','town','address','postcode']
    list_display = ['customer', 'phone']    
    search_fields = ['customer'] 


# @admin.register(ResetPassword)
# class ResetPasswordAdmin(admin.ModelAdmin):
#     readonly_fields = ['user','token','used','created']
#     list_display = ['user', 'token','used'] 


# admin.site.register(ProductSubscribe)


