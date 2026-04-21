from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import Order, OrderView
from django.core.mail import send_mail
from django.conf import settings


@receiver(pre_save, sender=Order)
def update_total_price_on_delivery(sender, instance, **kwargs):
    try:
        # Əgər obyekt mövcuddursa (update edilir)
        old_instance = Order.objects.get(pk=instance.pk)
        if old_instance.delivery_price == 0:
            instance.total_price += instance.delivery_price
    except Order.DoesNotExist:
        pass



@receiver(pre_save, sender=OrderView)
def send_status_update_email(sender, instance, **kwargs):
    if not instance.pk:
        return

    try:
        old_instance = OrderView.objects.get(pk=instance.pk)
    except OrderView.DoesNotExist:
        return

    if old_instance.status != instance.status:
        order = instance.order

        subject = f"Sifariş statusu dəyişdi (No-{order.id})"

        message = f"""
            Salam {order.first_name},

            Sifarişinizin statusu yeniləndi ✅

            Yeni status: {instance.status}

            Sifariş nömrəsi: {order.id}
            """
            
            
        if instance.status == "Təhvil Verildi":
            customer = order.customer
            bonus = round(order.total_price * 0.03, 2)  # 3%
            customer.customer_bonus.bonus += bonus
            customer.customer_bonus.save()
            
            message = f"""
                Salam {order.first_name},

                Sifarişinizin statusu yeniləndi ✅

                Yeni status: {instance.status}

                Sifariş nömrəsi: {order.id}
                
                {bonus} AZN məbləğində kəşbek hesabınıza əlavə edildi 🎁
                """
            
        
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [order.email] if order.email else [],
            fail_silently=True
        ) 
    
        
    