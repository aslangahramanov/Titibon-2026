from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

# Create your models here.




class Order(models.Model):
    customer = models.ForeignKey("user.Customer", related_name="order", on_delete=models.CASCADE, verbose_name=_('Müştəri'))
    first_name = models.CharField(max_length=100, verbose_name=_('Ad'))
    last_name = models.CharField(max_length=100, verbose_name=_('Soyad'))
    phone = models.CharField(max_length=100, verbose_name=_('Telefon'))
    email = models.EmailField(max_length=100, null=True, blank=True, verbose_name=_('Email'))
    country = models.CharField(max_length=100, verbose_name=_('Ölkə'))
    city = models.CharField(max_length=150, verbose_name=_('Şəhər'))
    town = models.CharField(max_length=150, null=True, blank=True, verbose_name=_('Kənd və ya Qəsəbə'))
    address = models.CharField(max_length=300, verbose_name=_('Adres'))
    postcode = models.CharField(max_length=20, verbose_name=_('Poçt Kodu'))
    pickup_location = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('Təhvil Alma Məntəqəsi'))
    pickup_date = models.DateField(null=True, blank=True, verbose_name=_('Təhvil Alma Tarixi'))
    pickup_time = models.TimeField(null=True, blank=True, verbose_name=_('Təhvil Alma Saatı'))
    products = models.TextField(verbose_name=_('Məhsullar'))
    bascet_price = models.FloatField(validators=[MinValueValidator(0)], verbose_name=_('Məhsulların Qiyməti'))
    payment_method = models.CharField(max_length=200, verbose_name=_('Ödəniş Metodu'))
    delivery_price = models.IntegerField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Çatdırılma Haqqı'))
    bonus_discount = models.FloatField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Bonus Endirimi'))
    coupon_discount = models.FloatField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Kupon Endirimi'))
    total_price = models.FloatField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Ümumi Ödəniş'))
    total_installment_price = models.FloatField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Ümumi Ödəniş (Taksitlə)'))
    installment_card = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('Taksit Kartının Növü'))
    installment_month = models.IntegerField(default=0, verbose_name=_('Bölünəcək Taksit Ayı'))
    month_installment_price = models.FloatField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Aylıq Taksit Ödənişi)'))
    notes = models.TextField(null=True, blank=True, verbose_name=_('Əlavə Qeyd'))
    show = models.BooleanField(default=False,verbose_name=_('Baxılma vəziyyəti'))
    create = models.DateField(auto_now_add=True, verbose_name=_('Sifariş Tarixi'))

    
    def __str__(self):
        return self.customer.user.get_full_name() + " " + "("+ "No -" + " " + str(self.id) + ")"
    
    
    
    class Meta:
        verbose_name =_("Sifarişlər")
        verbose_name_plural = _('Sifarişlər')



STATUS = [
    (_('Sifariş Götürüldü'), _('Sifariş Götürüldü')),
    (_('Hazırlanır'), _('Hazırlanır')),
    (_('Yoldadır'), _('Yoldadır')),
    (_('Təhvil Verildi'), _('Təhvil Verildi')),
]




class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items", verbose_name=_('Sifariş'))
    item = models.ForeignKey("shop.Product", on_delete=models.CASCADE, related_name="items", verbose_name=_("Məhsul"))
    product_title = models.CharField(max_length=100, null=True, blank=True, verbose_name=_("Məhsul Adı"))
    quantity = models.PositiveIntegerField(default=0, verbose_name=_("Say"))
    color = models.CharField(max_length=100, verbose_name=_("Rəng"), null=True, blank=True)
    size = models.CharField(max_length=100, verbose_name=_("Ölçü"), null=True, blank=True)
    
    

    def __str__(self):
        return f"No-{self.order.id}  /  {self.item.title}  /  {self.quantity} / {self.color}"
    
    
    def save(self, *args, **kwargs):
        self.product_title = self.item.title
        super().save(*args, **kwargs)
    

    class Meta:
        verbose_name = _("Sifariş Məhsulları")
        verbose_name_plural = _('Sifariş Məhsulları')






class OrderView(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name="order_detail", verbose_name=_('Sifariş'))
    status = models.CharField(max_length=100, choices=STATUS, default="Sifariş Götürüldü", verbose_name=_('Status'))
    did_pay = models.BooleanField(default=False, verbose_name=_('Ödənilib?'))
    create = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma Tarixi'))
    


    def __str__(self):
        return "No-" + str(self.order.id) + " " + self.status + " " + str(self.did_pay)
    

    class Meta:
        verbose_name = _("Sifariş Statusu")
        verbose_name_plural = _('Sifariş Statusu')







class Coupon(models.Model):
    title = models.CharField(max_length=100, verbose_name=_('Başlıq'))
    code = models.CharField(max_length=20, verbose_name=_('Kupon'))
    discount_percent = models.IntegerField(validators=[MinValueValidator(0)], default=0, verbose_name=_('Tətbiq Olunacaq Endirim'))
    discount_type = models.BooleanField(default=False, verbose_name=_('Endirim Növü Məbləğ Olacaq?'))
    used_customers = models.ManyToManyField("user.Customer",related_name='used_coupons', blank='true', verbose_name=_('İstifadə Edənlər'))
    start = models.DateTimeField(verbose_name=_('Başlama Tarixi'), null=True, blank=True)
    expire = models.DateTimeField(verbose_name=_('Bitiş Tarixi'))
    limit = models.IntegerField(null=True,blank=True, verbose_name=_('Limit'))
    created = models.DateTimeField(auto_now_add=True, verbose_name=_('Yaradılma Tarixi'))
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = _("Endirim Kuponu")
        verbose_name_plural =_('Endirim Kuponu')