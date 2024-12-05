from django.contrib import admin
from .models import *
from .forms import VillaImageForm, ProductImageForm
admin.site.site_header = 'پنل مدیریت'


def publish(self, request, queryset):
    queryset.update(status='p')


publish.short_description = "نمایش انتخاب شده ها"


def hide(self, request, queryset):
    queryset.update(status='h')


hide.short_description = "پنهان کردن انتخاب شده ها"


def perview(self, request, queryset):
    queryset.update(status='d')


perview.short_description = "پیشنمایش انتخاب شده ها"


class SettingImageAdmin(admin.StackedInline):
    model = PhotoSetting


class PortfolioImageAdmin(admin.StackedInline):
    model = PhotoPortfolio




class MessageAdmin(admin.ModelAdmin):
    fields = ['is_ready', 'title', 'email', 'phone', 'body']
    list_display = ['title', 'email', 'jCreated', 'is_ready', 'delete_button']
    list_filter = ('is_ready', 'created')
    search_fields = ('title', 'body', 'email', 'phone')
    save_on_top = True
    list_per_page = 10


class CategoryAdmin(admin.ModelAdmin):
    fields = ['status', 'typeCategory', 'parentCategory', 'title', 'slug', 'keywords', 'views', 'description', 'body', 'order']
    readonly_fields = ['views', ]
    list_display = ['title', 'typeCategory', 'order', 'status', 'views', 'delete_button', 'show_button']
    radio_fields = {'typeCategory': admin.HORIZONTAL}
    save_on_top = True
    list_per_page = 10
    actions = [publish, hide, perview]
    prepopulated_fields = {'slug': ('title', )}
    list_filter = ['typeCategory', 'order', 'status']
    change_form_template = 'admin/category_change_form.html'

class VillaImageAdmin(admin.TabularInline):
    model = PhotoVilla
    form = VillaImageForm
    extra = 1


class VillaAdmin(admin.ModelAdmin):
    fields = ['category', 'status', 'title', 'slug', 'keywords', 'views', 'code', 'duration', 'area', 'bed', 'service', 'thumbnail',
              'description', 'body']
    readonly_fields = ['views', ]
    list_display = ['thumbnail_tag', 'title', 'category', 'code', 'jCreated', 'views', 'status', 'delete_button', 'show_button']
    list_filter = ('created', 'status', 'category')
    search_fields = ('title', 'code', 'body')
    actions = [publish, hide, perview]
    save_on_top = True
    list_per_page = 10
    # exclude = ['author', ]
    prepopulated_fields = {'slug': ('title', )}
    inlines = [VillaImageAdmin]
    change_form_template = 'admin/villa_change_form.html' #NewlIne
    class Meta:
        model = Villa

class ProductImageAdmin(admin.TabularInline):
    model = PhotoProduct
    form = ProductImageForm
    extra = 1

class ProductAdmin(admin.ModelAdmin):
    fields = ['url_shop','category', 'status', 'title', 'slug', 'keywords', 'views', 'code', 'duration', 'roof', 'height', 'width',
              'length',
              'weight', 'wall', 'thumbnail','description', 'body']
    readonly_fields = ['views', ]
    list_display = ['thumbnail_tag', 'title', 'category', 'code', 'jCreated', 'views', 'status', 'delete_button', 'show_button']
    list_filter = ('created', 'status', 'category',)
    save_on_top = True
    list_per_page = 10
    actions = [publish, hide, perview]
    prepopulated_fields = {'slug': ('title', )}
    search_fields = ('title', 'code', 'body')
    inlines = [ProductImageAdmin]

    class Meta:
        model = Product


# ==== Portfolio Admin

class PortfolioAdmin(admin.ModelAdmin):
    fields = ['status', 'title', 'slug', 'keywords', 'views', 'city', 'area', 'bed', 'service', 'thumbnail']
    readonly_fields = ['views', ]
    list_display = ['thumbnail_tag', 'title', 'city', 'jCreated', 'status', 'views','delete_button', 'show_button']
    list_filter = ('city', 'status', 'publish',)
    save_on_top = True
    actions = [publish, hide, perview]
    list_per_page = 10
    prepopulated_fields = {'slug': ('title', )}
    search_fields = ('city', 'title',)
    inlines = [PortfolioImageAdmin]

    class Meta:
        model = Portfolio


class HelpAdmin(admin.ModelAdmin):
    fields = ['status', 'title', 'slug', 'body', 'thumbnail']
    list_display = ['thumbnail_tag', 'title', 'slug', 'status', 'delete_button', 'show_button']
    save_on_top = True
    prepopulated_fields = {'slug': ('title', )}
    actions = [publish, hide, perview]
    search_fields = ('body', 'title',)

    class Meta:
        model = Help


class SettingAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'keywords', 'logo_hdr', 'five_icon', 'CountUsers']
    readonly_fields = ['CountUsers', ]
    save_on_top = True
    inlines = [SettingImageAdmin]

    class Meta:
        model = Settings

# admin.site.register(IpAddress)
admin.site.register(Help, HelpAdmin)
admin.site.register(Villa, VillaAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Category, CategoryAdmin)
admin.site.register(Portfolio, PortfolioAdmin)
admin.site.register(Settings, SettingAdmin)
admin.site.register(Message, MessageAdmin)

