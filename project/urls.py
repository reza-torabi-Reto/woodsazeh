from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.sitemaps.views import sitemap
from sitemap import *

sitemaps = {
    'list': ListCateSitemap,
    'villas': VillaSitemap,
    'products': ProductSitemap,
    'portfolio': PortfolioSitemap,
    'help': HelpSitemap,
}
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('wooden.urls')),
    path('sitemap.xml/', sitemap, {'sitemaps': sitemaps}),
    path('', include(('wooden.urls', 'wooden'), namespace='wooden')),


    path('ckeditor/', include('ckeditor_uploader.urls')),
]
#
if settings.DEBUG:
    # import debug_toolbar
    # urlpatterns += [
    #     path('__debug__/', include(debug_toolbar.urls)),
    # ]
    # ---- enable for Debug خط زیر رو زمان دیپلوی کامنت میکنم
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

handler404 = 'wooden.views.error_404_view'








