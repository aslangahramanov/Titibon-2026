from django.urls import path
from . import views

app_name = 'user'

urlpatterns = [
    path("login/", views.login_view, name="login"),
    path("register/", views.register, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("cart/", views.cart, name="cart"),
    path("cart/add/", views.add_to_cart, name="add_to_cart"),
    path("cart/remove/", views.remove_from_cart, name="remove_from_cart"),
    path("cart/update-quantity/", views.update_cart_quantity, name="update_cart_quantity"),
    path("wishlist/", views.wishlist, name="wishlist"),
    path("wishlist/toggle/", views.toggle_wishlist, name="toggle_wishlist"),
    path("checkout/", views.checkout, name="checkout"),
    path("confirm-checkout/", views.confirm_checkout, name="confirm-checkout"),
    path("success-order/", views.success_order, name="success-order"),
    path("account/", views.account, name="account"),
    path("update-account-info/", views.update_account_info, name="update-account-info"),
    path("update-account/", views.update_account, name="update-account"),
    path("password-changes/", views.password_changes, name="password-changes"),
    path("get-card-list/", views.get_cart_data, name="get_cart_data"),
    path('apply-coupon/', views.apply_coupon, name='apply_coupon'),
    # path("add-to-cart/<int:pk>/", views.add_to_cart, name="add-to-cart"),
    # path("update-bascet-quantity/<int:pk>/", views.updated_cart_quantity, name="update-bascet-quantity"),
    # path("remove-product-cart/<int:pk>/", views.remove_product_cart, name="remove-product-cart"),
    # path("clean-cart/", views.clean_cart, name="clean-cart"),
    # path("clean-wishlist/", views.clean_wishlist, name="clean-wishlist"),
    # path("wish-product/<int:pk>/", views.wish_product, name="wish-product"),
    # path("unwish-product/<int:pk>/", views.unwish_product, name="unwish-product"),
    # path("muqayise/", views.compare, name="compare"),
    # path("remove-compare/<int:pk>/", views.product_remove_compare, name="remove-compare"),
    # path("product-add-compare/<int:pk>/", views.product_add_compare, name="product-add-compare"),
    # path('forgot-password/',views.forgot_password_view,name='forgot-password'),
    # path('reset-password/<str:token>/',views.reset_password_view,name='reset-password'),
    # path('reset-password-result/<str:color>/,<str:message>/',views.reset_password_result_view,name='reset-password-result'),

]