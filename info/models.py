from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from imagekit.models import ProcessedImageField
from colorfield.fields import ColorField
from django.utils.translation import gettext_lazy as _
from core.storage_backends import MediaStorage
# # Create your models here.



class StaticInfo(models.Model):
    header_logo = ProcessedImageField(
        upload_to="logo/",
        format='WEBP',
        options={'quality': 40}, 
        storage=MediaStorage(),
        verbose_name=_('Header Loqo'),
        null=True,
        blank=True
        )
    footer_logo = ProcessedImageField(
        upload_to="logo/",
        format='WEBP',
        options={'quality': 40}, 
        storage=MediaStorage(),
        verbose_name=_('Footer Loqo'),
        null=True,
        blank=True
        )
    breadcrumb_image = ProcessedImageField(
        upload_to="breadcrumb/",
        format='JPEG',
        options={'quality': 30}, 
        storage=MediaStorage(),
        verbose_name=_('Breadcrumb'),
        null=True,
        blank=True
        )
    footer_slogan = models.CharField(max_length=200, null=True, blank=True)
    work_time = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    phone = models.CharField(max_length=100, null=True, blank=True)
    address = models.CharField(max_length=200, null=True, blank=True)
    address_link = models.URLField(max_length=600, null=True, blank=True)
    map_link = models.TextField(null=True, blank=True)


    def __str__(self):
        return "Statik Məlumatlar"
    
    
    class Meta:
        verbose_name = "Statik Məlumatlar"
        verbose_name_plural =  "Statik Məlumatlar"




class SocialMedia(models.Model):
    facebook = models.URLField(max_length=500, null=True, blank=True)
    whatsapp = models.URLField(max_length=500, null=True, blank=True)
    instagram = models.URLField(max_length=500, null=True, blank=True)
    x = models.URLField(max_length=500, null=True, blank=True)
    tiktok = models.URLField(max_length=500, null=True, blank=True)
    telegram = models.URLField(max_length=500, null=True, blank=True)



    def __str__(self):
        return "Sosial Media Hesabları"
    
    
    class Meta:
        verbose_name = "Sosial Media Hesabları"
        verbose_name_plural =  "Sosial Media Hesabları"




class Slider(models.Model):
    title = models.CharField(max_length=200, verbose_name="Başlıq")
    top_text = models.CharField(max_length=100, verbose_name="Üst Mətn")
    link = models.URLField(max_length=500, verbose_name="Yönləndirmə Linki")
    image = ProcessedImageField(
        upload_to="slider/",
        format="WEBP",
        options={'quality': 30},
        storage=MediaStorage(),
        verbose_name="Şəkil",
        null=True,
        blank=True
    )
    
    mobile_image = ProcessedImageField(
        upload_to="slider/",
        format="JPEG",
        options={'quality': 25},
        storage=MediaStorage(),
        verbose_name="Mobil Şəkil",
        null=True,
        blank=True
    )
    
    
    def __str__(self):
        return self.title
    
    
    class Meta:
        verbose_name = "Slayder"
        verbose_name_plural =  "Slayder"
    
    
    
    
    
class Feature(models.Model):
    title = models.CharField(max_length=100, verbose_name="Başlıq")
    text = models.CharField(max_length=100, verbose_name="Mətn")
    icon = ProcessedImageField(
        upload_to="features-icon/",
        format="WEBP",
        options={'quality': 30},
        storage=MediaStorage(),
        verbose_name="Ikon",
        null=True,
        blank=True
    )
    color_code = ColorField(verbose_name="Rəng Kodu")
 
    
    def __str__(self):
        return self.title
    
    
    class Meta:
        verbose_name = "Özəllik"
        verbose_name_plural =  "Özəlliklər"
    
    




class Contact(models.Model):
    name = models.CharField(max_length=100,verbose_name=_('Ad'))
    email = models.EmailField(verbose_name=_('Email'))
    mobile = models.CharField(max_length=20, verbose_name=_('Telefon nömrəsi'))
    subject = models.CharField(max_length=200,verbose_name=_('Məzmun'))
    message = models.TextField(verbose_name=_('Mesaj'))
    create = models.DateField(auto_now_add=True,verbose_name=_('Yaradılma tarixi'))
    show = models.BooleanField(default=False,verbose_name=_('Baxılma vəziyyəti'))

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = _("Əlaqə")
        verbose_name_plural = _("Əlaqə")




class SpecialBanner(models.Model):
    title = models.CharField(max_length=100, verbose_name=_("Başlıq"))
    sub_title = models.CharField(max_length=100, verbose_name=_("Haqqında"))
    image = ProcessedImageField(
        upload_to="today-special/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Şəkil'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    related_link = models.URLField(max_length=500, verbose_name=_('Yönləndirmə Linki'))
    update = models.DateField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    create = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))

    def __str__(self):
            return self.title

    class Meta:
        verbose_name = _("Xüsusi Bannerlər")
        verbose_name_plural = _("Xüsusi Bannerlər")



class OfferWeek(models.Model):
    product = models.ManyToManyField("shop.Product", verbose_name=_("Məhsul"))
    discount_percent = models.IntegerField(validators=([MinValueValidator(0), MaxValueValidator(100)]), verbose_name=_("Endirim Faizi"))
    start_date = models.DateTimeField(verbose_name=_("Başlanğıc Tarixi"))
    expire_date = models.DateTimeField(verbose_name=_("Bitiş Tarixi"))
    
    
    def get_discounted_price(self):
        discounted_price = self.product.price * (self.discount_percent / 100)
        return f"{self.product.price - discounted_price}"
    
    def __str__(self):
        return str(self.expire_date) + " " + str(self.discount_percent) + "%"
    
    class Meta:
        verbose_name = _("Həftəlik Təklif")
        verbose_name_plural = _("Həftəlik Təklif")
    


# class Vacation(models.Model):
#     title = models.CharField(max_length=30,verbose_name=_('Ad'))
#     description = models.TextField(verbose_name=_('Vakansiyanın Təsviri'), null=True, blank=True)
#     demand = models.TextField(verbose_name=_('Xüsusi Tələblər'), null=True, blank=True)
#     location = models.CharField(max_length=50,verbose_name=_('Məkan'))
#     start_date = models.DateField(auto_now_add=True, verbose_name=_('Başlama Vaxtı'), null=True, blank=True)
#     expiry = models.DateField(verbose_name=_('Bitmə vaxtı'), null=True, blank=True)
#     create = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'), null=True, blank=True)
#     update = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə tarixi'), null=True, blank=True)


#     def __str__(self):
#         return self.title

#     class Meta:
#         verbose_name = _("Vakansiyalar")
#         verbose_name_plural = _("Vakansiyalar")


# class Application(models.Model):
#     name = models.CharField(max_length=50,verbose_name=_('Ad'))
#     last_name =models.CharField(max_length=50,verbose_name=_('Soyad'))
#     mobile = models.CharField(max_length=20,verbose_name=_('Telefon nömrəsi'))
#     mail = models.EmailField(verbose_name=_('Email'))
#     file = models.FileField(upload_to='vakansiya/',verbose_name=_('Fayl'))
#     update = models.DateField(auto_now=True,verbose_name=_('Yenilənmə tarixi'))
#     show = models.BooleanField(default=False,verbose_name=_('Baxılma vəziyyəti'))
#     create = models.DateField(auto_now_add=True,verbose_name=_('Yaradılma tarixi'))

#     def __str__(self):
#         return self.name
    

#     class Meta:
#         verbose_name = _("Müraciətlər")
#         verbose_name_plural = _("Müraciətlər")

class About(models.Model):
    title = models.CharField(max_length=50,verbose_name=_('Ad'))
    content = models.TextField(verbose_name=_('Məzmun'))
    image = ProcessedImageField(
        upload_to="about/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Şəkil'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    update = models.DateField(auto_now=True,verbose_name=_('Yenilənmə tarixi'))
    create = models.DateTimeField(auto_now_add=True,verbose_name=_('Yaradılma tarixi'))


    def __str__(self):
        return self.content 
    
    class Meta:
        verbose_name = _("Haqqımızda")
        verbose_name_plural = _("Haqqımızda")


      
       
# # Delivery API hazir deyil 
        
# class Delivery(models.Model):
#     longitude = models.CharField(max_length=100, verbose_name=_("Koordinat Uzunluğu"))
#     latitude = models.CharField(max_length=100, verbose_name=_("Koordinat Enliyi"))
#     radius = models.CharField(max_length=100, verbose_name=_("Radius (Metrlə)"))
#     description = models.TextField(verbose_name=_("Məzmun"))
    
    
#     def __str__(self):
#         return self.longitude + " \ " + self.latitude
    
#     class Meta:
#         verbose_name = _("Çatdırılma Şərtləri və Xəritə")
#         verbose_name_plural = _("Çatdırılma Şərtləri və Xəritə")
        

FAQ_CATEGORY = [
    ("payment", "Ödəniş"),
    ("delivery-returns", "Çatdırılma və Qaytarılma"),
    ("general", "Ümumi"),
]



class FAQ(models.Model):
    answer = models.CharField(max_length=100, verbose_name=_("Sual"))
    content = models.TextField(verbose_name=_("Cavab"))
    category = models.CharField(
        max_length=50,
        choices=FAQ_CATEGORY,
        verbose_name=_("Kateqoriya"),
        null=True,
        blank=True
    )

    def __str__(self):
        return self.answer

    class Meta:
        verbose_name = _("Sual və cavab")
        verbose_name_plural = _("Sual və cavablar")


class Banner(models.Model):
    title = models.CharField(max_length=50,verbose_name=_('Başlıq'), null=True, blank=True)
    image = ProcessedImageField(
        upload_to="banners/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Alt Reklam Banneri'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    mobile_image = ProcessedImageField(
        upload_to="banners/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Alt Reklam Banneri (Mobil)'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    
    def  __str__(self):
        return self.title 
    
    
    class Meta:
        verbose_name = _("Alt Reklam Banneri")
        verbose_name_plural = _("Alt Reklam Banneri")
        
        
        
        

        
class TrendingBanner(models.Model):
    title = models.CharField(max_length=50,verbose_name=_('Başlıq'), null=True, blank=True)
    image = ProcessedImageField(
        upload_to="banners/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Trend Reklam Banneri'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    
    image_two = ProcessedImageField(
        upload_to="banners/", 
        format='WEBP',
        options={'quality': 25},
        verbose_name=_('Ikinci Trend Reklam Banneri'),
        storage=MediaStorage(),
        null=True,
        blank=True
        )
    
    def  __str__(self):
        return self.title 
    
    
    class Meta:
        verbose_name = _("Trend Reklam Banneri")
        verbose_name_plural = _("Trend Reklam Banneri")