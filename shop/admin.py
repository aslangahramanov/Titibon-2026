from django.contrib import admin
from modeltranslation.admin import TranslationAdmin

from .models import (
    SuperCategory,
    SubCategory,
    ProductSize,
    Product,
    ProductImage,
    ProductAge,
    Brand,
    ProductDetail,
    Review,
    ProductColor,
    ProductColorStock
)

    



class ProductImageInline(admin.TabularInline):
    model = ProductImage
    readonly_fields = ['image_tag']
    extra = 1
    
    
class ProductDetailInline(admin.TabularInline):
    model = ProductDetail
    extra = 1



class ReviewInline(admin.TabularInline):
    model = Review
    extra = 1
    # readonly_fields=['customer','comment','star_count']


class ProductColorStockInline(admin.TabularInline):
    model = ProductColorStock
    extra = 1


@admin.register(Product)
class Product(TranslationAdmin):

    list_display = ['custom_title', 'artikul','product_code','in_stock','brand','price','sub_category']
    search_fields = ['title', 'artikul', 'product_code']
    readonly_fields = ['super_category', "discount"]
    list_filter = ['title', 'artikul','product_code','in_stock','brand','price','sub_category', 'age']
    inlines = [ProductColorStockInline,ProductImageInline,ProductDetailInline,ReviewInline]
    
    
    
    def custom_title(self, obj):
        return f"{obj.title} -- {obj.product_code}" 
    
    
    custom_title.short_description = 'Məhsul adı'
    

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


    
@admin.register(SuperCategory)
class SuperCategoryAdmin(TranslationAdmin):
    search_fields = ['name']  # Üst kategori adına göre arama yapabilmesi için
    readonly_fields = ['slug']
    group_fieldsets = True  


    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(SubCategory)
class SubCategoryAdmin(TranslationAdmin):
    list_display = ('id', 'name', 'category')  # Listeleme sırasında görünen alanlar
    search_fields = ('name', 'category__name')  # Arama seçenekleri
    autocomplete_fields = ['category']
    readonly_fields = ['slug'] 

    group_fieldsets = True  


    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    readonly_fields = ['product','comment','star_count','created'] 
    list_display = ['product','star_count','created', 'approve'] 
    list_filter = ['created','star_count']
    search_fields = ['product','created'] 




@admin.register(Brand)
class BrandAdmin(TranslationAdmin):
    list_display = ['id' ,'name']
    search_fields=['name']

    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



    
admin.site.register(ProductColor)
admin.site.register(ProductSize)
admin.site.register(ProductAge)
