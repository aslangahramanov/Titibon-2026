from django.shortcuts import render, redirect
from . import models
from shop import models as shop


def home(request):
    sliders = models.Slider.objects.all()
    features = models.Feature.objects.all()
    special_banners = models.SpecialBanner.objects.all()[:3]
    offer = models.OfferWeek.objects.last()
    banner = models.Banner.objects.last()
    trend_banner = models.TrendingBanner.objects.last()
    products = shop.Product.objects.all().order_by('-created')[:6]
    brands = shop.Brand.objects.all()

    
    context = {
        'sliders': sliders,
        'features': features,
        'special_banners': special_banners,
        'offer': offer,
        'banner': banner,
        'products': products,
        'brands': brands,
        'trend_banner': trend_banner
    }
    
    return render(request, "info/index.html", context=context)










def about(request):
    about = models.About.objects.last()
    
    return render(request, "info/about.html", {'about': about}) 




    
def contact(request):
    # bascet = None
    # sum_price = 0
    
    # if request.user.is_authenticated:
    #     bascet = request.user.customer.bascet.all()
    #     bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
    #     sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
    # contactinfo = ContacttheStore.objects.all()
    # form = ContactForm()
    # if request.method == 'POST':
    #     form = ContactForm(request.POST)
    #     if form.is_valid:
    #         form.save()
    #         return render(request, "contact-us.html",{'form':form,'result':'success'})
    #     return render(request, "contact-us.html",{'form':form,'result':'fail'})
    # super_categoryes = SuperCategory.objects.all()
    # sub_categoryes = SubCategory.objects.all()
    # context = {
    #     "super_categoryes": super_categoryes,
    #     "sub_categoryes": sub_categoryes,
    #     "form" : form,
    #     "contactinfo":contactinfo,
    #     "bascet": bascet,
    #     "sum_price": sum_price,
    # }
    return render(request, "info/contact.html")
    



# def error(request):
#     super_categoryes = SuperCategory.objects.all()
#     sub_categoryes = SubCategory.objects.all()
#     context = {
#         "super_categoryes": super_categoryes,
#         "sub_categoryes": sub_categoryes,
#     }
#     return render(request, "error-404.html", context=context)



def faq(request):
    general_faqs = models.FAQ.objects.filter(category="general")
    payment_faqs = models.FAQ.objects.filter(category="payment")
    return_faqs = models.FAQ.objects.filter(category="delivery-returns")
    
    context = {
        'general_faqs':general_faqs,
        'payment_faqs': payment_faqs,
        'return_faqs': return_faqs
    }
    
    return render(request, "info/faq.html", context=context)


# def delivery(request):
#     bascet = None
#     sum_price = 0
    
#     if request.user.is_authenticated:
#         bascet = request.user.customer.bascet.all()
#         bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#         sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
#     super_categoryes = SuperCategory.objects.all()
#     sub_categoryes = SubCategory.objects.all()
    
#     delivery = Delivery.objects.last()
    
#     context = {
#         "super_categoryes": super_categoryes,
#         "sub_categoryes": sub_categoryes,
#         "delivery": delivery,
#         "bascet": bascet,
#         "sum_price": sum_price,
#     }
#     return render(request, "delivery.html", context=context)



# def vacancies(request):
#     bascet = None
#     sum_price = 0
    
#     if request.user.is_authenticated:
#         bascet = request.user.customer.bascet.all()
#         bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#         sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
#     form = ApplicationForm()
#     if request.method == 'POST':
#         form = ApplicationForm(request.POST, files=request.FILES)
#         if form.is_valid():
#             form.save()
#             return render(request, "vacancies.html",{'form':form,'result':'success'})
#         return render(request, "vacancies.html",{'form':form,'result':'fail'})
    
#     super_categoryes = SuperCategory.objects.all()
#     sub_categoryes = SubCategory.objects.all()
#     vacations = Vacation.objects.all()

#     context = {
#         "super_categoryes": super_categoryes,
#         "sub_categoryes": sub_categoryes,
#         "vacations": vacations,
#         "form":form,
#         "bascet": bascet,
#         "sum_price": sum_price,
      
#     }
#     return render(request, "vacancies.html", context=context)

