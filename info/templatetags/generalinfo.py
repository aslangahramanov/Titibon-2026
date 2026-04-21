# from django.template import Library
# from django.db.models import Count


# register = Library()

# @register.simple_tag
# def customer_cart_info(request):
#     cart_count = 0
#     if request.user.is_authenticated:
#         customer = request.user.customer
#         cart_count = customer.bascet.count()
#         return {"cart_count": cart_count}
#     return {}

# @register.simple_tag
# def customer_wish_info(request):
#     wish_count = 0
#     if request.user.is_authenticated:
#         customer = request.user.customer
#         wish_count = customer.wishlist.count()
#         return {"wish_count": wish_count}
#     return {}