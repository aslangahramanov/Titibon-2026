from modeltranslation.translator import TranslationOptions,register
from .models import SuperCategory,SubCategory,Brand,Product,ProductDetail


@register(SuperCategory)
class SuperCategoryTranslationOptions(TranslationOptions):
    fields = ['name']

@register(SubCategory)
class SubCategoryTranslationOptions(TranslationOptions):
    fields = ['name','category']

@register(Brand)
class BrandTranslationOptions(TranslationOptions):
    fields = ('name','image')

    
@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ['title']

@register(ProductDetail)
class ProductDetailTranslationOptions(TranslationOptions):
    fields = ('title','text')

# @register(CheckoutAbout)
# class CheckAboutTranslationOptions(TranslationOptions):
#     fields = ('checktitle','checkcontent')

# @register(Advertising)
# class AdvertisingTranslationOptions(TranslationOptions):
#     fields = ('title','image')

# @register(Campaign)
# class CampaignTranslationOptions(TranslationOptions):
#     fields = ('title','content')

