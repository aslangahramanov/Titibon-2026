# from django.shortcuts import render, redirect,get_object_or_404
# from django.contrib.auth.decorators  import login_required
# from django.db.models import F, Sum
# from .models import Order, OrderView,Coupon, OrderItem
# from django.http import JsonResponse
# from shop.models import SubCategory, SuperCategory,Product
# from user.models import Bascet
# from django.core.mail import send_mail


# # Create your views here.


# @login_required(login_url="user:login")
# def order(request):
#     super_categoryes = SuperCategory.objects.all()
#     sub_categoryes = SubCategory.objects.all()
    
#     customer = request.user.customer
#     order = customer.order.last()
#     order_detail = order.order_detail
#     order_product = order.products.split(",")
    
#     bascet = None
#     sum_price = 0
    
#     if request.user.is_authenticated:
#         bascet = request.user.customer.bascet.all()
#         bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#         sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
  

#     context = {
#         "super_categoryes": super_categoryes,
#         "sub_categoryes": sub_categoryes,
#         "order": order,
#         "order_detail": order_detail,
#         "order_product": order_product,
#         "bascet": bascet,
#         "sum_price": sum_price,
#     }
    
#     return render(request, "order.html", context=context)

        
        
    




# @login_required(login_url="user:login")
# def order_view(request):
#     return render(request, "order-view.html")




# @login_required(login_url="user:login")
# def checkout(request):
#     # product1 = Product.objects.all()
#     customer = request.user.customer
#     bascet = customer.bascet.all()
#     bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#     sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
    
#     info = customer.info
#     bonus = customer.customer_bonus.bonus
#     delivery_price = 0
#     total_order_price = 0
#     campaign_price = 0
    
#     for item in bascet:
#         if item.product.is_campaign:
#             campaign_price = item.campaign_price
            

#     if sum_price is not None:
#         if sum_price < bonus:
#             bonus = sum_price
        
#         if sum_price >= 300:
#             total_order_price = float(sum_price - bonus)
#         else:
#             if request.POST.get("shipping-cost"):
#                 delivery_price = int(request.POST.get("shipping-cost"))
#             else:
#                 delivery_price = info.shipping_cost
#             total_order_price = (sum_price + delivery_price) - bonus

    
#     if campaign_price and campaign_price > 0 and total_order_price > campaign_price:
#         total_order_price -= campaign_price
        
        
#     if request.method == "POST":
#         customer = request.user.customer
#         bascet = customer.bascet.all()
#         order_data = request.POST
#         first_name = order_data.get("firstname")
#         last_name = order_data.get("lastname")
#         phone = order_data.get("phone")
#         country = order_data.get("country")
#         city = order_data.get("city")
#         town = order_data.get("town")
#         address = order_data.get("address")
#         postcode = order_data.get("postcode")
#         notes = order_data.get("notes")
#         payment_method = order_data.get("payment-method")
        
       

#         products = '\n'.join(f"{bascetitem.product.title} - {bascetitem.quantity} ədəd / {bascetitem.color} rəng" for bascetitem in bascet)

#         # bascet1 = Bascet.objects.all()
#         # product = Product.objects.all()

#         # basket_titles = [bascet_item.product.title for bascet_item in bascet1]
#         # basket_count = sum([bascet_item.quantity for bascet_item in bascet1])


#         # for product_item in product:
#         #     if product_item.title in basket_titles:
#         #         Product.objects.filter(title=product_item.title).update(count_sold=F('count_sold') + basket_count)

       

#         bascet1 = Bascet.objects.all()
      
#         product_quantity_dict = {}

#         for bascet_item in bascet1:
#             product_title = bascet_item.product.title
#             quantity = bascet_item.quantity
#             if product_title in product_quantity_dict:
#                 product_quantity_dict[product_title] += quantity
#             else:
#                 product_quantity_dict[product_title] = quantity

#         for product_title, quantity in product_quantity_dict.items():
#             Product.objects.filter(title=product_title).update(count_sold=F('count_sold') + quantity)

        

#         order = Order.objects.create(
#                 customer=customer,
#                 first_name = first_name,
#                 last_name = last_name,
#                 phone = phone,
#                 country = country,
#                 city = city,
#                 town = town,
#                 address = address,
#                 postcode = postcode,
#                 notes = notes,
#                 payment_method = payment_method,
#                 bascet_price = float(sum_price),
#                 delivery_price = int(delivery_price),
#                 bonus_discount = float(bonus),
#                 products = products,
#                 total_price = float(total_order_price),
#                 )
        
        
#         for item in bascet:
#             OrderItem.objects.create(
#                 order=order,
#                 item=item.product,
#                 quantity=item.quantity,
#                 color=item.color
#             )
        
        

#         OrderView.objects.create(order=order)
        
#         old_bonus = customer.customer_bonus.bonus
#         new_bonus = sum_price * 3 / 100
        
        
#         products_list = []

#         for bascetitem in bascet:
#             products_list.append({
#                 'product_code': bascetitem.product.product_code,
#                 'title': bascetitem.product.title,
#                 'quantity': bascetitem.quantity,
#                 'price': bascetitem.product.price,
#                 'color': bascetitem.color,
                
#             })
            
         

#         mail_products = '\n'.join(
#             f"Məhsul kodu: {product['product_code']} | Məhsul adı: {product['title']} | Miqdar: {str(product['quantity'])} ədəd | Qiymət: {product['price']} AZN"
#             for product in products_list
#         )
        

#         subject = 'Yeni Məhsul Sifarişi'
#         message = mail_products
#         from_email = 'info@titibon.az'
#         recipient_list = ['aslangahramanov99@gmail.com']
        
#         # html_message = render_to_string('reset-password.html', {'subject': subject, 'message': message})
#         # plain_message = strip_tags(html_message)
        
        
        
#         send_mail(subject, message, from_email, recipient_list)


#         if sum_price >= old_bonus:
#             customer.customer_bonus.bonus = 0
#             customer.customer_bonus.bonus = new_bonus
#         elif sum_price < old_bonus:
#             current_bonus = old_bonus - sum_price
#             customer.customer_bonus.bonus = current_bonus + new_bonus
#         customer.customer_bonus.save()
#         bascet.delete()
    
        
#         return redirect("order:order-page")
        
#     elif request.method == "GET":
#         bascet = None
#         sum_price = 0
    
#         if request.user.is_authenticated:
#             bascet = request.user.customer.bascet.all()
#             bascet = bascet.annotate(total_price=F("product__price") * F("quantity"))
#             sum_price = bascet.aggregate(sum_price=Sum("total_price")).get("sum_price")
        
#         context = {
#                 "info": info,
#                 "bonus": bonus,
#                 "bascet": bascet,
#                 "sum_price": sum_price,
#                 "total_order_price": total_order_price,
#                 "campaign_price": campaign_price,
#                 "bascet": bascet,
#                 "sum_price": sum_price,
#             }
        
#         return render(request, "checkout.html", context=context)
    
    
    
    


