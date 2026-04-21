from django.contrib import admin
from .models import Order, OrderView,Coupon, OrderItem
from modeltranslation.admin import TranslationAdmin
# Register your models here.



class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


class OrderViewInline(admin.TabularInline):
    model = OrderView
    extra = 0







@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    readonly_fields = ['customer','postcode','bonus_discount', 'coupon_discount', 'products','city','first_name','last_name','country','town', 'phone','address','notes','create','bascet_price', 'payment_method', 'total_price']
    list_display = ['customer','phone','total_price','payment_method','create', 'show']
    list_filter = ['create','show']
    inlines = [OrderItemInline, OrderViewInline]


@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ['title', 'code', 'discount_percent', 'created', 'start', 'expire', 'limit']



# @admin.register(OrderView)
# class OrderViewAdmin(admin.ModelAdmin):
#     list_display = ['order','status','did_pay']
#     list_filter = ['status','did_pay','create']