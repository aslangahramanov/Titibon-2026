from django.urls import path
from . import views

app_name = 'shop'


urlpatterns = [
    path("products/", views.shop, name="products"),
    path("product/<int:pk>/<str:slug>", views.single_product, name="product"),
    path("get-subcategories/<slug:slug>/", views.get_subcategories, name="get_subcategories"),
    path('product/<int:product_id>/quick-view/', views.product_quick_view, name='product_quick_view'),
    # path('review/<int:pk>/', views.review, name='review'),
    # path('indi-al/<int:pk>/', views.sell_now, name='sell-now'),
    # path('subscribe-product/<int:pk>', views.subscribe_product, name='subscribe-product')
]
