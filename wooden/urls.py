from django.urls import path, re_path
from .views import *
from django.conf import settings

name_app = 'wooden'

urlpatterns = [
        path('coming-soon/', staticpage, name='staticpage'),
        path('', home, name='home'),

        path('all-portfolio/', portfolio, name='portfolios'),
        re_path(r'all-portfolio/(?P<slug>[-\w]+)/', singlePortfolio, name='portfolio'),

        path('all-help/', helps, name='helps'),
        re_path(r'all-help/(?P<slug>[-\w]+)/', help, name='help'),

        re_path(r'category-wooden-villa/(?P<slug>[-\w]+)/', listVilla, name='villas'),
        re_path(r'wooden-villas/(?P<slug>[-\w]+)/', allVilla, name='allvilla'),
        re_path(r'wooden-villa/(?P<slug>[-\w]+)/', singeVilla, name='singlevilla'),
        re_path(r'category-wooden-product/(?P<slug>[-\w]+)/', listProduct, name='products'),
        re_path(r'wooden-products/(?P<slug>[-\w]+)/', allProduct, name='allproduct'),
        re_path(r'wooden-product/(?P<slug>[-\w]+)/', singeProduct, name='singleproduct'),

        path('all-plan/', plans, name='plans'),
        path('contact/', NewMessage.as_view(), name='contact'),
        path('search/', search, name='search'),
    ]
