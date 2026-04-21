from django.shortcuts import render,redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import login,authenticate,logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from .models import Bascet, CustomerInfo, Customer, CustomerBonus,Wishlist
from .models import Customer
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.messages import get_messages
from datetime import datetime
from shop.models import Product,SuperCategory, SubCategory
from order.models import Order, OrderView, OrderItem, Coupon
from django.db.models import F, Sum
from django.core.exceptions import ValidationError
import math
from django.http import JsonResponse
from django.core.exceptions import ObjectDoesNotExist
from django.views.decorators.http import require_POST
from .tasks import send_order_confirmation_email
from django.utils import timezone



def login_view(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # remember = request.POST.get('remember', False)
        user = authenticate(username=username,password=password)
        
        print("user", user)
        if user:
            login(request,user)
            # if not remember:
            #     request.session.set_expiry(0)
            return redirect('info:home')      
        return render(request,"user/login.html", {'fail':True})
    
    return render(request, "user/login.html")




def register(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    
    if request.method == 'POST':
        first_name = request.POST.get('name')
        last_name = request.POST.get('surname')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        re_password = request.POST.get('re-password')
        terms = request.POST.get('terms')

        # 1. Terms checkbox yoxlanışı
        if not terms:
            messages.error(request, "Qeydiyyat üçün şərtlərlə razılaşmalısınız.")
            return render(request, "user/register.html")

        # 2. Parollar uyğun gəlirmi?
        if password != re_password:
            messages.error(request, "Şifrələr uyğun deyil.")
            return render(request, "user/register.html")
        
        if len(password) < 8:
            messages.error(request, "Şifrə ən az 8 xarakter olmalıdır!")
            return render(request, "user/register.html")

        # 3. İstifadəçi artıq varmı?
        if User.objects.filter(username=username).exists():
            messages.error(request, "Bu istifadəçi adı artıq mövcuddur.")
            return render(request, "user/register.html")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Bu email ilə artıq qeydiyyat mövcuddur.")
            return render(request, "user/register.html")

        # 4. İstifadəçi yarat
        user = User.objects.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password
        )
        
        customer = Customer.objects.create(user=user)

        CustomerInfo.objects.create(customer=customer)
        CustomerBonus.objects.create(customer=customer)

        return redirect('user:login')

    return render(request, "user/register.html")



def logout_view(request):
    logout(request)
    return redirect('user:login')



# password_pattern = re.compile(r'^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$')




# @login_required(login_url="user:login")
# def password_changes(request):
#     if request.method == "POST":
#         new_password = request.POST.get("new_password")
#         new_password_again = request.POST.get("new_password_again")
#         user = request.user
#         fail_error = None
        
#         if user:
#             if new_password and new_password_again and new_password != new_password_again:
#                 fail_error = "Şifrələr eyni deyil."
#             elif new_password and new_password_again and not password_pattern.match(new_password):
#                 fail_error = "Şifrə ən az 1 hərf, 1 rəqəm və ümumi olaraq 8 xarakterdən ibarət olmalıdır."
#             else:
#                 user.set_password(new_password)
#                 user.save()
#                 logout(request)
#                 return JsonResponse({"success": True})
        
#         return JsonResponse({"success": False, "fail_error": fail_error})
#     else:
#         return redirect("info:home")



@login_required(login_url="user:login")
def account(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    customer = request.user.customer
    info = customer.info
    orders = OrderView.objects.filter(order__customer=customer)
    customerbonus = get_object_or_404(CustomerBonus, customer=customer)
    
    context = {
        "info": info,
        "orders": orders,
        "customerbonus": customerbonus,
    }
        
    return render(request, "user/account.html", context=context)



@login_required(login_url="user:login")
def update_account(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    if request.method == "POST":
        detail = request.POST
        try:
            customer = request.user.customer
            request.user.first_name = detail.get("first_name", request.user.first_name)
            request.user.last_name = detail.get("last_name", request.user.last_name)
            request.user.email = detail.get("email", request.user.email)
            customer.father_name = detail.get("father_name", customer.father_name)
            customer.gender = detail.get("gender", customer.gender)

            birth_date = detail.get("birthdate")
            if birth_date:
                birth_date = datetime.strptime(birth_date, "%Y-%m-%d").date()
                customer.birth_date = birth_date

            request.user.save()
            customer.save()

            messages.success(request, "Hesab məlumatlarınız uğurla yeniləndi.")
        except Exception as e:
            messages.error(request, f"Xəta baş verdi: {str(e)}")

        return redirect("user:account")

    return redirect("info:home")
    
    
    
@login_required(login_url="user:login")
def update_account_info(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    if request.method == "POST":
        info = request.POST
        try:
            customer = request.user.customer
            customer_info = CustomerInfo.objects.get(customer=customer)

            customer_info.city = info.get("city", customer_info.city)
            customer_info.address = info.get("address", customer_info.address)
            customer_info.town = info.get("town", customer_info.town)
            customer_info.building = info.get("building", customer_info.building)
            customer_info.postcode = info.get("postcode", customer_info.postcode)
            customer_info.phone = info.get("phone", customer_info.phone)
            customer_info.save()

            messages.success(request, "Çatdırılma məlumatlarınız uğurla yeniləndi.")
        except Exception as e:
            messages.error(request, f"Xəta baş verdi: {str(e)}")

        return redirect("user:account")

    return redirect("info:home")
    
    
    
@login_required(login_url="user:login")
def password_changes(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    if request.method == "POST":
        old_password = request.POST.get("old-password")
        new_password = request.POST.get("new-password")
        new_password_re = request.POST.get("new-password-re")
        
        if old_password == new_password:
            messages.error(request, "Köhnə və  Yeni şifrə eyni olmamalıdır.")
            return redirect("user:account")

        user = request.user

        if not user.check_password(old_password):
            messages.error(request, "Köhnə şifrə yanlışdır.")
            return redirect("user:account")

        if new_password != new_password_re:
            messages.error(request, "Yeni şifrələr uyğun deyil.")
            return redirect("user:account")

        user.set_password(new_password)
        user.save()

        # Şifrəni dəyişdikdən sonra sessiyanın pozulmaması üçün
        update_session_auth_hash(request, user)

        messages.success(request, "Şifrəniz uğurla yeniləndi.")
        return redirect("user:account")

    return redirect("info:home")





@login_required(login_url="user:login")
def cart(request):
    storage = get_messages(request)
    for _ in storage:
        pass  # bütün mesajlar silinir (consume edilir)
    sum_price = 0
    delivery = 10
        
    customer = request.user.customer
    bascet = customer.bascet.all()
    if bascet:
        bascet = customer.bascet.select_related('product').annotate(
        total_price=F("product__price") * F("quantity")
        )
        sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
    end_price = sum_price + delivery
        
        
    context = {
        "bascet": bascet,
        "sum_price": sum_price,
        "end_price": end_price,
        "delivery": delivery
    }

    return render(request, "user/cart.html", context=context)





@login_required(login_url="user:login")
def apply_coupon(request):

    code = request.GET.get("coupon_code")
    now = timezone.now()
    customer = request.user.customer

    try:
        coupon = Coupon.objects.get(code=code)

        # Start time
        if coupon.start and coupon.start > now:
            return JsonResponse({
                "success": False,
                "message": "Kupon hələ aktiv deyil."
            })

        # Expire
        if coupon.expire and coupon.expire < now:
            return JsonResponse({
                "success": False,
                "message": "Kuponun müddəti bitib."
            })

        # Limit
        if coupon.limit and coupon.used_customers.count() >= coupon.limit:
            return JsonResponse({
                "success": False,
                "message": "Kupon limiti dolub."
            })

        # Customer used
        if coupon.used_customers.filter(id=customer.id).exists():
            return JsonResponse({
                "success": False,
                "message": "Bu kuponu artıq istifadə etmisiniz."
            })

        # Basket
        bascet = customer.bascet.select_related("product").annotate(
            total_price=F("product__price") * F("quantity")
        )

        sum_price = bascet.aggregate(
            total=Sum("total_price")
        )["total"] or 0

        delivery = 0
        end_price = sum_price + delivery

        # Discount calculation
        if coupon.discount_type:  
            # Fixed amount
            coupon_discount = min(coupon.discount_percent, sum_price)

        else:
            # Percent discount
            coupon_discount = (sum_price * coupon.discount_percent) / 100

        coupon_discount = round(coupon_discount, 2)

        new_total = end_price - coupon_discount

        if new_total < 0:
            new_total = 0
            
        message = f"{coupon.discount_percent} AZN endirim tətbiq olundu" if coupon.discount_type else f"{coupon.discount_percent}% endirim tətbiq olundu"

        return JsonResponse({
            "success": True,
            "message": message,
            "discount": coupon_discount,
            "new_total": round(new_total, 2),
            "sum_price": round(sum_price, 2),
            "delivery": delivery
        })

    except Coupon.DoesNotExist:
        return JsonResponse({
            "success": False,
            "message": "Belə bir kupon tapılmadı."
        })



def add_to_cart(request):
    if request.user.is_authenticated:
        storage = get_messages(request)
        for _ in storage:
            pass  # bütün mesajlar silinir (consume edilir)
        if request.method == "POST":
            product_id = request.POST.get("product_id")
            size = request.POST.get("size")
            color = request.POST.get("color")
            quantity = int(request.POST.get("quantity"))

            try:
                product = Product.objects.get(pk=product_id)
                try:
                    bascet = Bascet.objects.get(
                        customer=request.user.customer,
                        product=product,
                        color=color,
                        size=size
                    )
                    bascet.quantity += quantity
                    bascet.save()
                except:
                    bascet = Bascet.objects.create(
                        customer=request.user.customer,
                        product=product,
                        color=color,
                        size=size,
                        quantity=quantity
                    )
            
                return JsonResponse({"status": "success"})
            except Product.DoesNotExist:
                return JsonResponse({"status": "error", "message": "Məhsul tapılmadı"})

        return JsonResponse({"status": "error", "message": "Yanlış istək"})
    
    return JsonResponse({"status": "error", "message": "Səbətə əlavə etmək üçün hesabınıza daxil olun"})
    
    



@login_required(login_url="user:login")
def update_cart_quantity(request):
    if request.method == "POST":
        item_id = request.POST.get("item_id")
        quantity = request.POST.get("quantity")

        try:
            cart_item = Bascet.objects.get(id=item_id, customer=request.user.customer)
            cart_item.quantity = int(quantity)
            cart_item.save()
            return JsonResponse({"status": "success", "new_quantity": cart_item.quantity})
        except Bascet.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Məhsul tapılmadı"})

    return JsonResponse({"status": "error", "message": "Yanlış istək"})




@login_required(login_url="user:login")
def remove_from_cart(request):
    if request.method == "POST":
        item_id = request.POST.get("item_id")
        try:
            item = Bascet.objects.get(pk=item_id, customer=request.user.customer)
            item.delete()
            return JsonResponse({"status": "success"})
        except Bascet.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Məhsul tapılmadı"})
    return JsonResponse({"status": "error", "message": "Yanlış istək"})




# @login_required(login_url="user:login")
# def clean_cart(request):
#     if request.method == "POST":
#         bascet = request.user.customer.bascet.all()
#         bascet.delete()
#         return redirect("user:cart")
#     else:
#         return redirect("user:cart")
        
    
    


@login_required(login_url="user:login")
def wishlist(request):
    wishlist = request.user.customer.wishlist.all()
  
    context = {
        'wishlist': wishlist,
    }
    
    return render(request, "user/wishlist.html", context=context)


@login_required(login_url="user:login")
def toggle_wishlist(request):
    print(request.POST, "REQUEST")
    if request.method == "POST":
        product_id = request.POST.get("product_id")
        print(product_id, "ID")
        try:
            product = Product.objects.get(pk=product_id)
            print(product, "Product")
            print(request.user.customer, "CUSTOMER")
            wishlist_item, created = Wishlist.objects.get_or_create(customer=request.user.customer, product=product)
            print(wishlist, "WISHLIST")
            if not created:
                wishlist_item.delete()
                return JsonResponse({"status": "removed"})
            return JsonResponse({"status": "added"})
        except Product.DoesNotExist:
            return JsonResponse({"status": "error", "message": "Məhsul tapılmadı"})
    return JsonResponse({"status": "error", "message": "Yanlış istək"})


    

# @login_required(login_url="user:login")
# def compare(request):
#     bascet = None
#     sum_price = 0
    
#     if request.user.is_authenticated:
#         bascet = request.user.customer.bascet.all()
#         bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#         sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
#     super_categoryes = SuperCategory.objects.all()
#     sub_categoryes = SubCategory.objects.all()
#     customer = request.user.customer
#     products = Compare.objects.filter(customer=customer)
#     context = {
#         "super_categoryes": super_categoryes,
#         "sub_categoryes": sub_categoryes,
#         "products": products,
#         "bascet": bascet,
#         "sum_price": sum_price,
#     }
#     return render(request, "compare.html", context=context)




# @login_required(login_url="user:login")
# def product_add_compare(request, pk):
#     customer = request.user.customer
#     product = get_object_or_404(Product, pk=pk)
#     compare = Compare.objects.create(
#         customer = customer,
#         product = product,
#     )
#     compare.save()
    
#     return redirect("user:compare")



# @login_required(login_url="user:login")
# def product_remove_compare(request, pk):
#     product = get_object_or_404(Compare, pk=pk)
#     product.delete()
#     return redirect("user:compare")


# def forgot_password_view(request):
#     if request.method == 'POST':
#         email = request.POST.get('email')
#         user = User.objects.filter(email=email).first()
#         if user:
#             ResetPassword.objects.filter(user=user).update(used=True)
#             rp =  ResetPassword.objects.create(user=user)
#             url = request.build_absolute_uri(rp.get_absolute_url())
#             message = f'Bu bağlantıdan şifrənizi yeniləyin{url}'
#             subject = 'Şifrəni yenilə.'
#             sender = settings.EMAIL_HOST_USER
#             send_mail(subject,message,sender,[email])
#             return redirect('user:reset-password-result',color='success',message='Mail uğurla göndərildi.')
#         else:
#             return render(request,'forgot_password.html',{'status':'invalid_user'})
#     return render(request,'forgot_password.html')


# def reset_password_view(request,token):
#     rp = ResetPassword.objects.filter(token=token).first()
#     if rp and rp.is_valid():
#         if request.method == 'GET':
#             form = PasswordResetForm(initial={'token':token})
#             return render(request,'reset-password.html',{'form':form})
#         else:
#             form = PasswordResetForm(request.POST)
#             if form.is_valid():
#                 form.save()
#                 return redirect('user:reset-password-result',color='success',message='Şifrə uğurla yeniləndi.')
#             return render(request,'reset-password.html',{'form':form})
#     else:
#         return redirect('user:reset-password-result',color='danger',message='Bu bağlantı keçərsizdir.')


# def reset_password_result_view(request,color,message):
#     return render(request,'reset-password-result.html',{'color':color,'message':message})

@login_required(login_url="user:login")
def checkout(request):
    customer = request.user.customer
    use_bonus = request.GET.get('use_bonus')
    coupon_code = request.GET.get('use_coupon')
    sum_price = 0
    delivery = 0
    discount = 0
    coupon_discount = 0
    if use_bonus == "yes":
        discount = customer.customer_bonus.bonus

    
    bascet = customer.bascet.all()
    bascet = customer.bascet.select_related('product').annotate(
        total_price=F("product__price") * F("quantity")
        )
    sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
    end_price = sum_price + delivery - discount
    
        
    if coupon_code and coupon_code != "no":
        coupon = Coupon.objects.get(code=coupon_code)
        limit = coupon.limit or sum_price 
        applicable_amount = min(sum_price, limit)

        discount_amount = applicable_amount * (coupon.discount_percent / 100)
        coupon_discount = round(discount_amount, 2)
        new_price = sum_price - coupon_discount
        end_price = new_price + delivery - discount
    
        
    context = {
        "bascet": bascet,
        "sum_price": sum_price,
        "end_price": end_price,
        "delivery": delivery,
        "discount": discount,
        "coupon_discount": coupon_discount
    }
    return render(request, 'user/checkout.html', context=context)




def success_order(request):
    return render(request, 'user/success-order.html')




@login_required
@require_POST
def confirm_checkout(request):
    try:
        customer = request.user.customer
        delivery_type = request.POST.get("delivery_type")

        payment_method = request.POST.get("payment_method")
        use_bonus = request.POST.get("use_bonus")
        use_coupon = request.POST.get("use_coupon")
        
        installment_card = request.POST.get("installment_card")
        installment_month = request.POST.get("installment_month")
        month_installment_price = request.POST.get("month_installment_price")
        
        
        if delivery_type == "delivery":
            first_name = request.POST.get("name")
            last_name = request.POST.get("surname")
            phone = request.POST.get("phone")
            email = request.POST.get("email")
            country = request.POST.get("country")
            city = request.POST.get("city")
            town = request.POST.get("town")
            address = request.POST.get("address")
            postcode = request.POST.get("postcode")
            pickup_location = None
            pickup_date = None
            pickup_time = None
            notes = request.POST.get("notes")

        elif delivery_type == "pickup":
            first_name = request.POST.get("pickup_name")
            last_name = request.POST.get("pickup_surname")
            phone = request.POST.get("pickup_phone")
            country = request.POST.get("pickup_country")
            city = ""
            town = ""
            address = ""
            postcode = ""
            email = ""
            pickup_location = request.POST.get("pickup_location")
            notes = request.POST.get("pickup_notes")
            pickup_date_str = request.POST.get("pickup_date")
            pickup_time_str = request.POST.get("pickup_time")
            pickup_date = None
            pickup_time = None

            # 📆 Tarix (YYYY-MM-DD)
            if pickup_date_str:
                try:
                    pickup_date = datetime.strptime(pickup_date_str, "%Y-%m-%d").date()
                except ValueError:
                    return JsonResponse({"success": False, "message": "Tarix formatı yanlışdır."}, status=400)

            # 🕒 Saat (HH:MM)
            if pickup_time_str:
                try:
                    pickup_time = datetime.strptime(pickup_time_str, "%H:%M").time()
                except ValueError:
                    return JsonResponse({"success": False, "message": "Saat formatı yanlışdır."}, status=400)
            

        else:
            return JsonResponse({"success": False, "message": "Seçim tapılmadı"}, status=400)

        # 🛒 Səbət məhsulları
        bascet = customer.bascet.all()
        product_summary = ", ".join([f"{item.product.title} x{item.quantity}" for item in bascet])
        bascet_price = sum(item.product.price * item.quantity for item in bascet)

        total_price = bascet_price
        
        coupon_discount = 0
        
        if use_coupon != "no":
            coupon = Coupon.objects.get(code=use_coupon)
            limit = coupon.limit or bascet_price 
            applicable_amount = min(bascet_price, limit)
            discount_amount = applicable_amount * (coupon.discount_percent / 100)
            coupon_discount = round(discount_amount, 2)
            new_price = bascet_price - coupon_discount
            total_price = new_price
            
            coupon.used_customers.add(customer)
        
        
        if total_price > 100:
            delivery_price = 0
        elif delivery_type == "delivery":
            delivery_price = 10
        else:
            delivery_price = 0
            
            
            
        old_bonus = customer.customer_bonus.bonus
        bonus_discount = 0

        if use_bonus == "yes":
            if total_price <= old_bonus:
                bonus_discount = total_price
                old_bonus -= total_price
                total_price = 0
            else:
                total_price -= old_bonus
                bonus_discount = old_bonus
                old_bonus = 0        
        
                
        if installment_card and installment_month and month_installment_price:
            total_installment_price = round((int(installment_month) * float(month_installment_price)), 2)
        else:
            total_installment_price = 0
            installment_month = 0
            month_installment_price = 0
        
        order = Order.objects.create(
            customer=customer,
            first_name=first_name,
            last_name=last_name,
            phone=phone,
            email=email,
            country=country,
            city=city,
            town=town,
            address=address,
            postcode=postcode,
            pickup_location=pickup_location,
            pickup_date=pickup_date,
            pickup_time=pickup_time,
            products=product_summary,
            bascet_price=bascet_price,
            delivery_price=delivery_price,
            bonus_discount=bonus_discount,
            coupon_discount=coupon_discount,
            total_installment_price=total_installment_price,
            installment_card=installment_card,
            installment_month=installment_month,
            month_installment_price=month_installment_price,
            total_price=total_price,
            payment_method=payment_method,
            notes=notes
        )
        
        products_html = ""

        # 🧾 OrderItem
        for item in bascet:
            OrderItem.objects.create(
                order=order,
                item=item.product,
                product_title=item.product.title,
                quantity=item.quantity,
                color=item.color,
                size=item.size
            )
            
            item_total_price = item.quantity * item.product.price
            image_url = request.build_absolute_uri(item.product.images.first().image.url)
            
            products_html += f"""
            <table width="100%" cellpadding="0" cellspacing="0" style="margin-bottom: 20px;">
            <tr>
                <td width="100" valign="top">
                <img src="{image_url}" alt="{item.product.title}" style="width: 100px; border-radius: 4px;">
                </td>
                <td style="padding-left: 15px;">
                <p style="margin: 0; font-weight: bold; color: #007bff;">{item.product.title}</p>
                <p style="margin: 4px 0;">{item.quantity} ədəd × {item.product.price} AZN</p>
                <p style="margin: 0;"><strong>AZN = {item_total_price} AZN</strong></p>
                </td>
            </tr>
            </table>
            """


        OrderView.objects.create(order=order)
        bascet.delete()

        bonus_percent = 3
        new_bonus = math.ceil(total_price * bonus_percent / 100)
        customer.customer_bonus.bonus = old_bonus
        customer.customer_bonus.save()
        
        
        
        # ✅ E-poçt göndər
        subject = "Sifarişiniz qəbul olundu - Titibon.az"
        html_message = f"""
            <!DOCTYPE html>
            <html lang="az">
            <head>
            <meta charset="UTF-8">
            <title>Sifariş Təsdiqi</title>
            </head>
            <body style="font-family: Arial, sans-serif; background-color: #f7f7f7; padding: 20px;">
            <table width="100%" cellpadding="0" cellspacing="0" style="max-width: 600px; margin: auto; background-color: #ffffff; border-radius: 10px; overflow: hidden;">
                <tr>
                <td style="padding: 20px;">
                    <h2 style="margin-bottom: 0;">Salam, {first_name} {last_name},</h2>
                    <p style="margin-top: 8px;">Sifarişiniz üçün təşəkkür edirik! Aşağıda sifarişinizin detalları ilə tanış ola bilərsiniz:</p>
                    <p style="font-weight: bold;">Sifariş nömrəsi: #{order.id}</p>

                    {products_html}

                    <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">
                    <p style="font-size: 16px;">Ara cəmi: <strong>{order.total_price} AZN</strong></p>
                    <p style="font-size: 18px; font-weight: bold;">Sifarişin cəmi: {order.total_price} AZN</p>

                    <p style="margin-top: 25px;">Sifarişinizi ən qısa zamanda emal edəcəyik. Təsdiq üçün sizə zəng və ya SMS göndəriləcək.</p>
                    <p style="font-size: 13px; color: #777;">Suallarınız varsa və ya yardıma ehtiyacınız olarsa, komandamız sizə kömək etməyə hazırdır.</p>

                    <p style="margin-top: 30px;">Hörmətlə,<br><strong>Titibon.az</strong></p>
                </td>
                </tr>
                <tr>
                <td style="background-color: #eeeeee; padding: 15px; text-align: center; font-size: 12px;">
                    Bu mesaj avtomatik göndərilmişdir. Əlaqə: <a href="mailto:info@titibon.az">info@titibon.az</a> | {phone}
                </td>
                </tr>
            </table>
            </body>
            </html>
            """


        try:
            send_order_confirmation_email(
                subject=subject,
                body="",
                html_message=html_message,
                to_emails=["info@titibon.az", request.user.email]
            )
                                    
        except Exception as mail_error:
            print("Mail göndərilmədi:", mail_error)
                

        return JsonResponse({"success": True})

    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)}, status=500)



def get_cart_data(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "login_required"}, status=401)

    customer = request.user.customer
    bascet = customer.bascet.select_related("product").annotate(
        total_price=F("product__price") * F("quantity")
    )
    sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price") or 0

    products = []
    for item in bascet:
        products.append({
            "id": item.product.id,
            "title": item.product.title,
            "image": item.product.images.first().image.url if item.product.images.exists() else "",
            "rotate_degree": item.product.images.first().degree if item.product.images.exists() else 0,
            "price": float(item.product.price),
            "quantity": item.quantity,
            "total": float(item.total_price),
        })

    return JsonResponse({
        "products": products,
        "total": float(sum_price),
    })