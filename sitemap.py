from django.contrib.sitemaps import Sitemap
from wooden.models import *
# from django.urls import reverse



class ListCateSitemap(Sitemap):
    def items(self):
        return Category.objects.all()



class VillaSitemap(Sitemap):
    name = 'ویلا'
    def items(self):
        return Villa.objects.all().order_by('publish')

    def lastmod(self, obj):
        return obj.updated


class ProductSitemap(Sitemap):
    def items(self):
        return Product.objects.all().order_by('publish')

    def lastmod(self, obj):
        return obj.updated


class PortfolioSitemap(Sitemap):
    def items(self):
        return Portfolio.objects.all().order_by('publish')

    def lastmod(self, obj):
        return obj.updated


class HelpSitemap(Sitemap):
    def items(self):
        return Help.objects.all()