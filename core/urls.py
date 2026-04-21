from django.contrib import admin
from django.urls import path, re_path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.i18n import set_language
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include("info.urls")),
    path('shop/', include("shop.urls")),
    path('blog/', include("blog.urls")),
    path('auth/', include("user.urls")),
]


if 'rosetta' in settings.INSTALLED_APPS:
    urlpatterns += [
        re_path(r'^rosetta/', include('rosetta.urls'))
    ]
    
    
    
urlpatterns += i18n_patterns(
    *urlpatterns,
    prefix_default_language=True,
)


urlpatterns += [
    path("i18n/", include("django.conf.urls.i18n")),
]

    
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

