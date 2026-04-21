from .models import StaticInfo, SocialMedia
from shop import models as shop
from django.db.models import Count, Sum, F
from django.core.exceptions import ObjectDoesNotExist

def static_info(request):
    static_info = StaticInfo.objects.last()
    
    return {"static_info": static_info}



def social_media(request):
    social_media = SocialMedia.objects.last()
    
    return {"social_media": social_media}



def categories(request):
    categories = shop.SuperCategory.objects.annotate(product_count=Count('products'))
    
    return {"categories": categories}
    
    
    
def header_bascet(request):
    if request.user.is_authenticated:
        try:
            customer = request.user.customer
            bascet = customer.bascet.select_related('product').annotate(
                total_price=F("product__price") * F("quantity")
            )
            sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        except ObjectDoesNotExist:
            bascet = None
            sum_price = 0
    else:
        bascet = None
        sum_price = 0

    return {
        "header_bascet": bascet,
        "sum_price": sum_price or 0
    }

    
    
def wishlist(request):
    try:
        if request.user.is_authenticated and not request.user.is_staff:
            wishlist_ids = request.user.customer.wishlist.values_list("product_id", flat=True)
        else:
            wishlist_ids = []
    except ObjectDoesNotExist:
        wishlist_ids = []    
        
    return {
        "wishlist_ids": wishlist_ids
    }