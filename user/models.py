from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils.timezone import localtime, timedelta
from django.urls import reverse
from django.utils.translation import gettext_lazy as _

# Create your models here.


CITY = [
    (_('Abşeron'), _('Abşeron')),
    (_('Ağcabədi'), _('Ağcabədi')),
    (_('Ağdam'), _('Ağdam')),
    (_('Ağdaş'), _('Ağdaş')),
    (_('Ağstafa'), _('Ağstafa')),
    (_('Ağsu'), _('Ağsu')),
    (_('Astara'), _('Astara')),
    (_('Bakı'), _('Bakı')),
    (_('Balakən'), _('Balakən')),
    (_('Bərdə'), _('Bərdə')),
    (_('Beyləqan'), _('Beyləqan')),
    (_('Biləsuvar'), _('Biləsuvar')),
    (_('Cəbrayıl'), _('Cəbrayıl')),
    (_('Cəlilabad'), _('Cəlilabad')),
    (_('Daşkəsən'), _('Daşkəsən')),
    (_('Füzuli'), _('Füzuli')),
    (_('Gədəbəy'), _('Gədəbəy')),
    (_('Gəncə'), _('Gəncə')),
    (_('Goranboy'), _('Goranboy')),
    (_('Göyçay'), _('Göyçay')),
    (_('Göygöl'), _('Göygöl')),
    (_('Hacıqabul'), _('Hacıqabul')),
    (_('İmişli'), _('İmişli')),
    (_('İsmayıllı'), _('İsmayıllı')),
    (_('Kəlbəcər'), _('Kəlbəcər')),
    (_('Kürdəmir'), _('Kürdəmir')),
    (_('Laçın'), _('Laçın')),
    (_('Lənkəran'), _('Lənkəran')),
    (_('Lerik'), _('Lerik')),
    (_('Masallı'), _('Masallı')),
    (_('Mingəçevir'), _('Mingəçevir')),
    (_('Naftalan'), _('Naftalan')),
    (_('Naxçıvan'), _('Naxçıvan')),
    (_('Neftçala'), _('Neftçala')),
    (_('Oğuz'), _('Oğuz')),
    (_('Ordubad'), _('Ordubad')),
    (_('Qax'), _('Qax')),
    (_('Qazax'), _('Qazax')),
    (_('Qəbələ'), _('Qəbələ')),
    (_('Qobustan'), _('Qobustan')),
    (_('Quba'), _('Quba')),
    (_('Qubadlı'), _('Qubadlı')),
    (_('Qusar'), _('Qusar')),
    (_('Saatlı'), _('Saatlı')),
    (_('Sabirabad'), _('Sabirabad')),
    (_('Salyan'), _('Salyan')),
    (_('Samux'), _('Samux')),
    (_('Sədərək'), _('Sədərək')),
    (_('Şabran'), _('Şabran')),
    (_('Şahbuz'), _('Şahbuz')),
    (_('Şamaxı'), _('Şamaxı')),
    (_('Şəki'), _('Şəki')),
    (_('Şəmkir'), _('Şəmkir')),
    (_('Şərur'), _('Şərur')),
    (_('Şirvan'), _('Şirvan')),
    (_('Şuşa'), _('Şuşa')),
    (_('Siyəzən'), _('Siyəzən')),
    (_('Sumqayıt'), _('Sumqayıt')),
    (_('Tərtər'), _('Tərtər')),
    (_('Tovuz'), _('Tovuz')),
    (_('Ucar'), _('Ucar')),
    (_('Xaçmaz'), _('Xaçmaz')),
    (_('Xankəndi'), _('Xankəndi')),
    (_('Xızı'), _('Xızı')),
    (_('Xocalı'), _('Xocalı')),
    (_('Xocavənd'), _('Xocavənd')),
    (_('Yardımlı'), _('Yardımlı')),
    (_('Yevlax'), _('Yevlax')),
    (_('Zaqatala'), _('Zaqatala')),
    (_('Zəngilan'), _('Zəngilan')),
    (_('Zərdab'), _('Zərdab')),
]



GENDER = [
    (_('Kişi'), _('Kişi')),
    (_('Qadın'), _('Qadın')),
]




class Customer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='customer', verbose_name=_('Müştəri'))
    father_name = models.CharField(max_length=100, verbose_name=_('Ata adı'), null=True, blank=True)
    gender = models.CharField(choices=GENDER, max_length=50, verbose_name=_('Cinsi'), null=True, blank=True)
    birth_date = models.DateField(verbose_name=_('Doğum tarixi'), null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    
    def __str__(self):
        return self.user.get_full_name()
    
    @property
    def ad(self):
        return self.user.first_name
    
    @property
    def soyad(self):
        return self.user.last_name
    
    @property
    def email(self):
        return self.user.email
    
    @property
    def istifadeci_adi(self):
        return self.user.username
    
    
    class Meta:
        verbose_name = _("Müştəri")
        verbose_name_plural = _('Müştərilər')
    
    
    
    
    


    
class CustomerInfo(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='info', verbose_name=_('Müştəri'))
    phone = models.CharField(max_length=50, verbose_name=_('Telefon nömrəsi'), null=True, blank=True)
    country = models.CharField(max_length=100, verbose_name=_('Ölkə'), default="Azərbaycan")
    city = models.CharField(choices=CITY, max_length=100, verbose_name=_('Şəhər'), null=True, blank=True)
    town = models.CharField(max_length=100, verbose_name=_('Kənd və ya Qəsəbə'), null=True, blank=True)
    building = models.CharField(max_length=100, verbose_name=_('Bina'), null=True, blank=True)
    address = models.CharField(max_length=200, verbose_name=_('Adres'), null=True, blank=True)
    postcode = models.CharField(max_length=50, verbose_name=_('Poçt Kodu'), null=True, blank=True)


    
    class Meta:
        verbose_name = _('Müştəri Məlumatları')
        verbose_name_plural = _('Müştəri Məlumatları')
    
    
    def __str__(self):
        return self.customer.user.get_full_name()
    
    


class Wishlist(models.Model):
    product = models.ForeignKey('shop.Product',on_delete=models.CASCADE,verbose_name=_('Məhsul'),related_name='wishlistproduct')
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, verbose_name=_('Müştəri'),related_name="wishlist")
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    updated = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    
    
    def __str__(self):
        return self.customer.user.get_full_name()
    
    class Meta:
        verbose_name = _('İstək Listi')
        verbose_name_plural = _('İstək Listi')


class Bascet(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='bascet', verbose_name=_('Müştəri'))
    product = models.ForeignKey("shop.Product", on_delete=models.CASCADE, related_name="bascet", verbose_name=_("Məhsul"))
    quantity = models.IntegerField(validators=([MinValueValidator(1)]), verbose_name=_('Miqdar'))
    size = models.CharField(max_length=50 ,verbose_name=_('Ölçü'))
    color = models.CharField(max_length=50 ,verbose_name=_('Rəng'))
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma tarixi'))
    updated = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə tarixi'))
    
    
    def __str__(self):
        return self.customer.user.get_full_name()
    
    class Meta:
        ordering = ["-created"]
        verbose_name = _('Səbət')
        verbose_name_plural = _('Səbət')
        


# class Compare(models.Model):
#     customer = models.ForeignKey(Customer, models.CASCADE, related_name='compare', verbose_name=_('Müştəri'))
#     product = models.ForeignKey("shop.Product", on_delete=models.CASCADE, related_name="compare", verbose_name=_("Məhsul"))
#     created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma Tarixi'))
#     updated = models.DateTimeField(auto_now=True, verbose_name=_('Yenilənmə Tarixi'))


#     def __str__(self):
#         return self.customer.user.get_full_name()
    
    
#     class Meta:
#         verbose_name = _('Məhsul Müqayisəsi')
#         verbose_name_plural = _('Məhsul Müqayisəsi')
    
    

class CustomerBonus(models.Model):
    customer = models.OneToOneField(Customer, on_delete=models.CASCADE, related_name='customer_bonus', verbose_name=_('Müştəri'))
    bonus = models.FloatField(default=0 ,validators=([MinValueValidator(0)]), verbose_name=_('Bonus'))
    
    def __str__(self):
        return self.customer.user.get_full_name() + " " + str(self.bonus)
    

    class Meta:
        verbose_name = _('Müştəri Bonusu')
        verbose_name_plural = _('Müştəri Bonusu')



# class ResetPassword(models.Model):
#     user = models.ForeignKey('auth.User',on_delete=models.CASCADE,verbose_name=_('İstifadəçi'))
#     token = models.CharField(max_length=100,verbose_name=_('Token'))
#     used = models.BooleanField(default=False,verbose_name=_('İstifadə edilib'))
#     created = models.DateTimeField(auto_now_add=True,verbose_name=_('Yaradılma Tarixi'))

#     def save(self,*args,**kwargs):
#         self.token = self.token or token_urlsafe(50)
#         return super().save(*args,**kwargs)
    
#     def is_valid(self):
#         not_used = not self.used
#         not_expired = (localtime() - timedelta(days=1)) < self.created
#         return not_expired and not_used

#     def get_absolute_url(self):
#         return reverse("user:reset-password", kwargs={"token": self.token})
    
#     class Meta:
#         verbose_name = _('Şifrəni Yenilə')
#         verbose_name_plural = _('Şifrəni Yenilə')
        



# class ProductSubscribe(models.Model):
#     product = models.ForeignKey("shop.Product", on_delete=models.CASCADE, related_name="subscribe", verbose_name=_('Abunə Olunan Məhsul'))
#     customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="subscribe", verbose_name=_('Abunə Olan İstifadəçi'))
#     phone = models.CharField(max_length=100, null=True, blank=True)
#     quantity = models.IntegerField(validators=([MinValueValidator(1)]), verbose_name=_('Miqdar'))
#     day = models.CharField(max_length=20, verbose_name=_('Gün'))
#     address = models.TextField(verbose_name=_('Adres'))
#     show = models.BooleanField(default=False,verbose_name=_('Baxılma vəziyyəti'))
    
    
    
#     class Meta:
#         verbose_name = _('Abunəlik')
#         verbose_name_plural = _('Abunəlik')
        
#     def __str__(self):
#         return f"{self.customer}, - {self.product}'a Abunə oldu"


