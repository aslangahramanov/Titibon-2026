# import django_filters as filters
# from .models import Product, ProductColor, Brand, SubCategory


# class ProductFilter(filters.FilterSet):
#     min_price = filters.NumberFilter(field_name="price", lookup_expr='gt')
#     max_price = filters.NumberFilter(field_name="price", lookup_expr='lt')
#     color = filters.ModelMultipleChoiceFilter(field_name="color__title", to_field_name="title", queryset=ProductColor.objects.all())
#     category = filters.CharFilter(field_name="super_category", lookup_expr='name')
#     brand = filters.CharFilter(field_name="brand", lookup_expr='name')
    
        
#     class Meta:
#         model = Product
#         fields = []
