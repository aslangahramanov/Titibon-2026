from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.db.models import  Count
from django.db.models import F, Sum, Avg
from .models import Product, Brand, SubCategory, SuperCategory, ProductColor,Review, ProductDetail, ProductSize, ProductAge
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.db.models import Q



def shop(request):
    sub_categoryes = SubCategory.objects.all()
    current_page = int(request.GET.get("page", 1))  
    
    query_params = request.GET.copy()
    query_params.pop('page', None)
    context_query = query_params.urlencode()
    
    all_products = Product.objects.all().order_by('-created')    
    
    search_input = request.GET.get("search")
    
    search_category = request.GET.get("search-category")
    
    if search_category:
        s_category = get_object_or_404(SuperCategory, slug=search_category)
        all_products = all_products.filter(super_category=s_category).order_by('-created')
    
    if search_input:
        search_category = request.GET.get("search-category")
        all_products = all_products.filter(
            Q(title__icontains=search_input) |
            Q(product_code__icontains=search_input)
        ).order_by('-created')

        if search_category:
            s_category = get_object_or_404(SuperCategory, slug=search_category)
            all_products = all_products.filter(super_category=s_category).order_by('-created')
    

    order_by_filter = request.GET.get("orderby")
    
    if order_by_filter == "asc-price":
        all_products = all_products.order_by("price")
    elif order_by_filter == "desc-price":
        all_products = all_products.order_by("-price")
    elif order_by_filter == "lates":
        all_products = all_products.order_by("-created")
    elif order_by_filter == "old":
        all_products = all_products.order_by("created")
    elif order_by_filter == "asc-alpha":
        all_products = all_products.order_by("title")
    elif order_by_filter == "desc-alpha":
        all_products = all_products.order_by("-title")
    elif order_by_filter == "discounted":
        all_products = all_products.filter(discount__gt=0)
        
        
        
    # FILTER  
    
    filter_categories = request.GET.getlist("category")
    filter_sub = request.GET.getlist("sub-cat")
    filter_brands = request.GET.getlist("brand")
    filter_ages = request.GET.getlist("age")
    filter_colors = request.GET.getlist("color")
    min_price = request.GET.get("price_min")
    max_price = request.GET.get("price_max")
        
        
    if filter_categories:
        all_products = all_products.filter(super_category__slug__in=filter_categories)
        
    if filter_sub:
        all_products = all_products.filter(sub_category__slug__in=filter_sub)
        
    if filter_brands:
        all_products = all_products.filter(brand__slug__in=filter_brands)
        
    if filter_ages:
        all_products = all_products.filter(age__pk__in=filter_ages)
        
    if filter_colors:
        all_products = all_products.filter(color__pk__in=filter_colors)
        
    if min_price:
        all_products = all_products.filter(price__gte=min_price)
    if max_price:
        all_products = all_products.filter(price__lte=max_price)
        
        

        
        
    paginator = Paginator(all_products, 16)
    page = paginator.page(current_page)
    products = page.object_list
  
    brands = Brand.objects.annotate(product_count=Count('products'))
    sizes = ProductSize.objects.all()
    ages = ProductAge.objects.annotate(product_count=Count('products'))
    colors = ProductColor.objects.annotate(product_count=Count('products'))
    product_count = all_products.count()
    
    
    context = {
        "page": page,
        "paginator": paginator,
        "products": products,
        "brands": brands,
        "product_count": product_count,
        "sizes": sizes,
        "ages": ages,
        "colors": colors,
        "filter_categories": filter_categories,
        "filter_brands": filter_brands,
        "filter_ages": filter_ages,
        "filter_colors": filter_colors,
        "min_price": min_price,
        "max_price": max_price,
        "context_query": context_query,
    }
    return render(request, "shop/shop.html", context=context)




def single_product(request, pk, *args, **kwargs):
    product = get_object_or_404(Product, pk=pk)
    similar_products = Product.objects.filter(sub_category=product.sub_category).exclude(pk=pk)
    avg_rating = Review.objects.filter(product=product).aggregate(avg=Avg('star_count')).get('avg') or 0
   
    
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        comment = request.POST.get("comment")
        rating = request.POST.get("rating")
        
        review = Review.objects.create(
            name = name,
            email = email,
            comment = comment,
            product=product,
            star_count = int(rating)         
        )
    
    
    context = {
            'product':product,
            'similar_products':similar_products,
            'avg_rating': avg_rating,

    }

    
    return render(request, "shop/shop-details.html", context=context)






def product_quick_view(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    first_image = product.images.first()
    avg_rating = Review.objects.filter(product=product).aggregate(avg=Avg('star_count')).get('avg') or 0

    return JsonResponse({
        "id": product.id,
        "title": product.title,
        "price": str(product.price),
        "old_price": str(product.old_price) if product.old_price else "",
        "description": product.description,
        "category": product.super_category.name if product.super_category else "",
        "image_url": first_image.image.url if first_image else "",
        "image_degree": first_image.degree if first_image else 0,
        "in_stock": product.in_stock,
        "avg_rating": avg_rating,
        
    })



def get_subcategories(request, slug):
    try:
        parent = SuperCategory.objects.get(slug=slug)
        subcategories = parent.sub_category.all()
        data = {
            "subcategories": [{"id": c.id, "name": c.name, "slug": c.slug} for c in subcategories]
        }
        return JsonResponse(data)
    except SuperCategory.DoesNotExist:
        return JsonResponse({"subcategories": []})
