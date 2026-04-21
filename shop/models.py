from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.contrib.admin import display
from django.utils.html import format_html
from user.models import Customer
from uuid import uuid4
from django.urls import reverse,reverse_lazy
from django.utils import timezone
from django.db.models import Avg
from .utils import sluggenerator
from django.utils.translation import gettext_lazy as _
from order.models import Order
from imagekit.models import ProcessedImageField
from colorfield.fields import ColorField
from core.storage_backends import MediaStorage




class SuperCategory(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name=_('Üst Kateqoriya Adı'))
    image = ProcessedImageField(
        upload_to="super-category/",
        format='PNG',
        options={'quality': 15},
        storage=MediaStorage(),
        verbose_name=_('Üst Kateqoriya Şəkli'),
        null=True,
        blank=True
    )
    slug = models.SlugField(null=True, blank=True)
    icon = models.TextField(verbose_name=_('Üst Kateqoriya İkonu'), null=True, blank=True)
    
    
    def save(self, *args, **kwargs):
        if self.name:
            self.slug = sluggenerator(self.name)
        
        super().save(*args, **kwargs)


    def __str__(self):
        return self.name
    
    
    class Meta:
        verbose_name = _("Üst Kateqoriyalar")
        verbose_name_plural = _("Üst Kateqoriyalar")
    


class SubCategory(models.Model):
    category = models.ForeignKey(SuperCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="sub_category", verbose_name=_('Üst Kateqoriya'))
    name = models.CharField(max_length=100, verbose_name=_('Alt Kateqoriya Adı'))
    slug = models.SlugField(null=True, blank=True)
    
    
    def save(self, *args, **kwargs):
        if self.name:
            self.slug = sluggenerator(self.name)
        
        super().save(*args, **kwargs)
    
    
    def __str__(self):
        return self.name
    
    
    class Meta:
        verbose_name = _("Alt Kateqoriyalar")
        verbose_name_plural =_("Alt Kateqoriyalar")
    
    
    
class Brand(models.Model):
    name = models.CharField(max_length=50, verbose_name=_('Marka Adı'))
    image = ProcessedImageField(
        upload_to="brands/",
        format='PNG',
        options={'quality': 10}, 
        storage=MediaStorage(),
        verbose_name=_('Marka Şəkli'), 
        null=True, 
        blank=True
        )
    slug = models.SlugField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    updated = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    
    
    def save(self, *args, **kwargs):
        if self.name:
            self.slug = sluggenerator(self.name)
        
        super().save(*args, **kwargs)


    @display(description='Movcud Sekil')
    def image_tag(self):
        return format_html(f'<img width="40" src="{self.image.url}">')
    
    def __str__(self):
        return self.name
    
    
    
    class Meta:
        verbose_name = _("Markalar")
        verbose_name_plural = _("Markalar")

       



class ProductSize(models.Model):
    value = models.CharField(max_length=10, unique=True, verbose_name=_('Ölçü'))
    
    
    def __str__(self):
        return self.value
    
    
    class Meta:
        verbose_name = _("Ölçülər")
        verbose_name_plural = _("Ölçülər")
        
    
COLOR = [
    (_('qirmizi'), _('Qırmızı')),
    (_('mavi'), _('Mavi')),
    (_('yasil'), _('Yaşıl')),
    (_('qara'), _('Qara')),
    (_('ag'), _('Ağ')),
    (_('boz'), _('Boz')),
    (_('qehveyi'), _('Qəhvəyi')),
    (_('sari'), _('Sarı')),
    (_('cehrayi'), _('Çəhrayı')),
    (_('narinci'), _('Narıncı')),
    (_('benovseyi'), _('Bənövşəyi')),
]
        
        
        
class ProductColor(models.Model):
    title = models.CharField(max_length=50, verbose_name=_("Reng adı"), null=True, blank=True)
    color = ColorField()
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _("Rənglər")
        verbose_name_plural = _("Rənglər")
        
        
        


class ProductAge(models.Model):
    title = models.CharField(max_length=50, verbose_name=_("Yaş Aralığı"), null=True, blank=True)
    
    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _("Yaş Aralığı")
        verbose_name_plural = _("Yaş Aralığı")
        




class Product(models.Model):
    super_category = models.ForeignKey(SuperCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="products", verbose_name=_('Üst Kateqoriya'))
    sub_category = models.ForeignKey(SubCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name="products", verbose_name=_('Alt Kateqoriya'))
    title = models.TextField(max_length=500, verbose_name=_('Məhsulun Adı'))
    description = models.TextField(verbose_name=_('Məhsul Haqqında'))
    count_sold= models.IntegerField(default=0, verbose_name=_('count sold'))
    product_code = models.CharField(max_length=200, verbose_name=_('Məhsul Kodu'))
    price = models.FloatField(validators=([MinValueValidator(0)]), verbose_name=_('Məhsulun Qiyməti'))
    old_price = models.FloatField(validators=([MinValueValidator(0)]), null=True, blank=True, verbose_name=_('Məhsulun Əvvəlki Qiyməti'))
    discount = models.IntegerField(default=0, verbose_name=_("Endirim Faizi"))
    size = models.ManyToManyField(ProductSize, related_name="products", blank=True, verbose_name=_('Məhsul Ölçüləri'))
    color = models.ManyToManyField(ProductColor, related_name="products", blank=True, verbose_name=_('Məhsul Rəngləri'))
    age = models.ManyToManyField(ProductAge, related_name="products", blank=True, verbose_name=_('Məhsul Yaş Aralığı'))
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, related_name="products", verbose_name=_('Məhsulun Markası'))
    artikul = models.CharField(max_length=20, unique=True, verbose_name="Artikul", null=True, blank=True)
    is_campaign = models.BooleanField(default=False,verbose_name=_('Kampaniya'))
    is_gift = models.BooleanField(default=False,verbose_name=_('Hədiyyə'))
    is_new = models.BooleanField(default=True, verbose_name=_('Yenidir'))
    in_stock = models.BooleanField(default=True, verbose_name=_('Stokda Var'))
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    updated = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    slug = models.SlugField(max_length=500, null=True, blank=True)

    
    
    def save(self, *args, **kwargs):
        if self.title:
            self.slug = sluggenerator(self.title)
            
        if self.sub_category:
            self.super_category = self.sub_category.category
        
        if self.old_price:
            diff = self.old_price - self.price
            discount = (diff / self.old_price) * 100
            self.discount = round(discount, 2)
        
        super().save(*args, **kwargs)
        
        
    
    
    def __str__(self):
        return self.title + " ( " + self.product_code + " ) " 
    
    

    @property
    def average_star_count(self):
        reviews = self.reviews.all()
        if reviews:
            result =  reviews.aggregate(average=Avg('star_count')).get('average')
        else:
            result = 0
        return result
    

    def get_absolute_url(self):
        return reverse_lazy("shop:product", kwargs={"pk": self.pk, "slug": str(self.slug)})
    
    class Meta:
        verbose_name = _("Məhsullar")
        verbose_name_plural = _("Məhsullar")





class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE,null=True,blank=True, related_name="images", verbose_name=_('Məhsul'))
    image = ProcessedImageField(
        upload_to="product/",
        format='JPEG',
        options={'quality': 50}, 
        storage=MediaStorage(),
        verbose_name=_('Məhsulun Şəkli')
        )
    degree = models.IntegerField(default=0, validators=([MinValueValidator(0)]), verbose_name=_('Döndərmə Bucağı'))
    order = models.IntegerField(validators=([MinValueValidator(1)]), verbose_name=_('Göstərilmə Öncəliyi'))
    

    @display(description='Movcud Sekil')
    def image_tag(self):
        return format_html(f'<img width="200" src="{self.image.url}">')
    
    
    class Meta:
        verbose_name = _("Məhsul Şəkilləri")
        verbose_name_plural = _("Məhsul Şəkilləri")
        ordering = ['order']
    



    
class ProductDetail(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, verbose_name=_('Məhsul'), related_name="details")
    title = models.CharField(max_length=200, verbose_name=_("Özəllik Adı"))
    text = models.CharField(max_length=200, verbose_name=_("Özəllik"))


    class Meta:
        verbose_name = _("Məhsul Əlavə Özəlliklər")
        verbose_name_plural = _('Məhsul Əlavə Özəlliklər')
        
        
    def __str__(self):
        return self.product.title    
        
        
        




class Review(models.Model):
    name = models.CharField(max_length=200, null=True, blank=True)
    email = models.EmailField(max_length=200, null=True, blank=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="reviews", verbose_name=_('Məhsul'))
    comment = models.TextField(verbose_name=_('Rəy'))
    star_count = models.IntegerField(validators=([MinValueValidator(1), MaxValueValidator(5)]), verbose_name=_('Dərəcələndirmə'))
    approve = models.BooleanField(default=False, verbose_name=_("Təsdiqlə"))
    created = models.DateField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    updated = models.DateField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    
    
    class Meta:
        verbose_name = _("Məhsul Dərəcələndirməsi")
        verbose_name_plural = _("Məhsul Dərəcələndirməsi")
        

    def __str__(self):
        return self.product.title
    




class ProductColorStock(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="color_stock", verbose_name=_('Məhsul'))
    color = models.ForeignKey(ProductColor, on_delete=models.CASCADE, related_name="color_stock", verbose_name=_('Rəng'))
    stock = models.BooleanField(default=True, verbose_name=_('Stokda Var?'), help_text=_('Bu rəng stokda varsa işarətləyin'))



    class Meta:
        verbose_name = _("Məhsul Rəng Stoku")
        verbose_name_plural = _("Məhsul Rəng Stoku")