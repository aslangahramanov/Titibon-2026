from django.contrib import admin
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _
from .models import (
    StaticInfo,
    SocialMedia,
    Slider,
    Feature,
    Contact,
    SpecialBanner,
    OfferWeek,
    About,
    FAQ,
    Banner,
    TrendingBanner,
)


# ======= helper-lar =======
def _img_preview(obj, field_name, height=60):
    f = getattr(obj, field_name, None)
    if f and getattr(f, "url", None):
        return mark_safe(f'<img src="{f.url}" height="{height}" style="border-radius:6px" />')
    return "-"


# ======= Singleton-ə yaxın modellər =======
@admin.register(StaticInfo)
class StaticInfoAdmin(admin.ModelAdmin):
    list_display = ("__str__", "email", "phone", "work_time", "address")
    search_fields = ("email", "phone", "address", "footer_slogan", "work_time")
    readonly_fields = ("header_logo_preview", "footer_logo_preview", "breadcrumb_image_preview")
    fieldsets = (
        (_("Loqolar"), {
            "fields": (
                ("header_logo", "header_logo_preview"),
                ("footer_logo", "footer_logo_preview"),
                ("breadcrumb_image", "breadcrumb_image_preview"),
            )
        }),
        (_("Əlaqə və məkan"), {
            "fields": ("work_time", "email", "phone", "address", "address_link", "map_link", "footer_slogan")
        }),
    )
    list_per_page = 20

    @admin.display(description=_("Header Loqo"))
    def header_logo_preview(self, obj):
        return _img_preview(obj, "header_logo")

    @admin.display(description=_("Footer Loqo"))
    def footer_logo_preview(self, obj):
        return _img_preview(obj, "footer_logo")

    @admin.display(description=_("Breadcrumb şəkli"))
    def breadcrumb_image_preview(self, obj):
        return _img_preview(obj, "breadcrumb_image")

    # Tək obyekt saxlanması üçün (istəsən aktivləşdir)
    # def has_add_permission(self, request):
    #     return not StaticInfo.objects.exists()


@admin.register(SocialMedia)
class SocialMediaAdmin(admin.ModelAdmin):
    list_display = ("__str__", "facebook", "instagram", "x", "tiktok", "telegram", "whatsapp")
    search_fields = ("facebook", "instagram", "x", "tiktok", "telegram", "whatsapp")
    list_per_page = 20

    # Tək obyekt saxlamaq istəsən:
    # def has_add_permission(self, request):
    #     return not SocialMedia.objects.exists()


# ======= Kontent modelləri =======
@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = ("title", "top_text", "link", "image_preview", "mobile_image_preview")
    search_fields = ("title", "top_text", "link")
    readonly_fields = ("image_preview", "mobile_image_preview")
    fieldsets = (
        (None, {"fields": ("title", "top_text", "link")}),
        (_("Şəkillər"), {"fields": (("image", "image_preview"), ("mobile_image", "mobile_image_preview"))}),
    )
    ordering = ("id",)

    @admin.display(description=_("Şəkil"))
    def image_preview(self, obj):
        return _img_preview(obj, "image")

    @admin.display(description=_("Mobil şəkil"))
    def mobile_image_preview(self, obj):
        return _img_preview(obj, "mobile_image")


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ("title", "text", "icon_preview", "color_code")
    search_fields = ("title", "text")
    readonly_fields = ("icon_preview",)
    fields = ("title", "text", "color_code", "icon", "icon_preview")

    @admin.display(description=_("İkon"))
    def icon_preview(self, obj):
        return _img_preview(obj, "icon")


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "mobile", "subject", "create", "show")
    list_filter = ("show", "create")
    search_fields = ("name", "email", "mobile", "subject", "message")
    readonly_fields = ("create",)
    date_hierarchy = "create"
    actions = ("mark_as_reviewed", "mark_as_unreviewed")

    @admin.action(description=_("Seçilənləri baxılıb kimi işarələ"))
    def mark_as_reviewed(self, request, queryset):
        queryset.update(show=True)

    @admin.action(description=_("Seçilənləri baxılmayıb kimi işarələ"))
    def mark_as_unreviewed(self, request, queryset):
        queryset.update(show=False)


@admin.register(SpecialBanner)
class SpecialBannerAdmin(admin.ModelAdmin):
    list_display = ("title", "sub_title", "update", "create", "image_preview", "related_link")
    readonly_fields = ("image_preview", "create", "update")
    search_fields = ("title", "sub_title", "related_link")
    fieldsets = (
        (None, {"fields": ("title", "sub_title", "related_link")}),
        (_("Vaxt Məlumatı"), {"fields": ("create", "update")}),
        (_("Şəkil"), {"fields": ("image", "image_preview")}),
    )
    date_hierarchy = "create"
    ordering = ("-create",)

    @admin.display(description=_("Şəkil"))
    def image_preview(self, obj):
        return _img_preview(obj, "image")


@admin.register(OfferWeek)
class OfferWeekAdmin(admin.ModelAdmin):
    list_display = ("id", "discount_percent", "start_date", "expire_date", "products_count")
    list_filter = ("start_date", "expire_date", "discount_percent")
    search_fields = ("product__title",)
    filter_horizontal = ("product",)
    date_hierarchy = "start_date"
    ordering = ("-start_date",)

    @admin.display(description=_("Məhsul sayı"))
    def products_count(self, obj):
        return obj.product.count()


@admin.register(About)
class AboutAdmin(admin.ModelAdmin):
    list_display = ("title", "update", "create", "image_preview")
    search_fields = ("title", "content")
    readonly_fields = ("image_preview", "create", "update")
    fields = ("title", "content", "image", "image_preview", "create", "update")
    ordering = ("-create",)

    @admin.display(description=_("Şəkil"))
    def image_preview(self, obj):
        return _img_preview(obj, "image")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("answer", "category")
    list_filter = ("category",)
    search_fields = ("answer", "content")
    fields = ("answer", "content", "category")


@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ("title", "image_preview", "mobile_image_preview")
    search_fields = ("title",)
    readonly_fields = ("image_preview", "mobile_image_preview")
    fields = ("title", ("image", "image_preview"), ("mobile_image", "mobile_image_preview"))

    @admin.display(description=_("Şəkil"))
    def image_preview(self, obj):
        return _img_preview(obj, "image")

    @admin.display(description=_("Mobil şəkil"))
    def mobile_image_preview(self, obj):
        return _img_preview(obj, "mobile_image")


@admin.register(TrendingBanner)
class TrendingBannerAdmin(admin.ModelAdmin):
    list_display = ("title", "image_preview", "image_two_preview")
    search_fields = ("title",)
    readonly_fields = ("image_preview", "image_two_preview")
    fields = ("title", ("image", "image_preview"), ("image_two", "image_two_preview"))

    @admin.display(description=_("Şəkil 1"))
    def image_preview(self, obj):
        return _img_preview(obj, "image")

    @admin.display(description=_("Şəkil 2"))
    def image_two_preview(self, obj):
        return _img_preview(obj, "image_two")
