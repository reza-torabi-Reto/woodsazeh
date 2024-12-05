from django.shortcuts import render
from django.http import HttpResponseNotFound, HttpResponseRedirect
from django.template.loader import render_to_string
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView
from .models import *
from .forms import AddMessageForm
from django.db.models import F

from django.db.models import Q


# Create your views here.


class NewMessage(SuccessMessageMixin, CreateView):
    model = Message
    form_class = AddMessageForm
    template_name = 'wooden/new-message.html'
    success_url = reverse_lazy('wooden:contact')

    success_message = 'پیام شما با موفقیت ثبت شد'


def error_404_view(request, *args, **kwargs):
    err = render_to_string("404.html")
    return HttpResponseNotFound(err)


def staticpage(request):
    return render(request, "wooden/staticpage.html")


def home(request):
    try:
        status_site = Settings.objects.all()[0].status
        if status_site == 'p':
            allVilla = Villa.objects.filter(status='p').order_by('?').only('slug', 'code', 'area', 'thumbnail')[:8]
            allproduct = Product.objects.filter(status='p').order_by('?').only('slug', 'code', 'thumbnail')[:12]
            mySyte = Settings.objects.only("title", "description", "keywords", "five_icon", "clip", "logo_hdr", ).get(
                status='p')
            context = {
                'allvilla': allVilla,
                'allproduct': allproduct,
                'mySite': mySyte,
            }
            return render(request, "wooden/home.html", context)
        else:
            return HttpResponseRedirect("coming-soon")

    except:
        return HttpResponseRedirect("coming-soon")

# ویلاها
def listVilla(request, slug):
    if request.user.is_authenticated:
        context = {
            'cate': get_object_or_404(Category, Q(slug=slug) & Q(typeCategory='v') & ~Q(status='h')),
            'list': Villa.objects
                        .order_by('?')
                        .filter(Q(category=get_object_or_404(Category.objects.only('id'), slug=slug).id) & ~Q(status='h'))
                        .only('slug', 'code', 'title', 'area', 'thumbnail')[:8],
            'help': Help.objects
                        .filter(~Q(status='h')).only('slug', 'title', 'thumbnail'),
        }
        return render(request, "wooden/list-villa.html", context)
    else:
        context = {
            'cate': get_object_or_404(Category, slug=slug, typeCategory='v', status='p'),
            'list': Villa.objects
                        .order_by('?')
                        .filter(category=get_object_or_404(Category.objects.only('id'), slug=slug).id, status='p')
                        .only('slug', 'code', 'title', 'area', 'thumbnail')[:8],
            'help': Help.objects.filter(status='p').only('slug', 'title', 'thumbnail'),
        }
        Category.objects.viewsPlus(slug=slug)
        return render(request, "wooden/list-villa.html", context)
    return error_404_view()


from django.core.paginator import Paginator
def allVilla(request, slug):
    if request.user.is_authenticated:
        villas = Villa.objects.filter(Q(category=get_object_or_404(Category.objects.only('slug'), slug=slug).id) & ~Q(status='h'))\
            .only('slug', 'title', 'code', 'area', 'thumbnail',)
        paginator = Paginator(villas, 10)
        page_number = request.GET.get('page')
        list_villa = paginator.get_page(page_number)

        context = {
            'cate': get_object_or_404(Category.objects.only('title'), Q(slug=slug) & Q(typeCategory='v') & ~Q(status='h')),
            'list': list_villa,
        }
        return render(request, "wooden/all-villa.html", context)
    else:
        villas = Villa.objects.filter(category=get_object_or_404(Category.objects.only('slug'), slug=slug).id, status='p')\
            .only('slug', 'title', 'code', 'area', 'thumbnail')
        paginator = Paginator(villas, 10)
        page_number = request.GET.get('page')
        list_villa = paginator.get_page(page_number)
        context = {
            'cate': get_object_or_404(Category.objects.only('title'), slug=slug, typeCategory='v', status='p'),
            'list': list_villa,
        }
        return render(request, "wooden/all-villa.html", context)
    return error_404_view()

def singeVilla(request, slug):
    if request.user.is_authenticated:
        context = {
            'villa': get_object_or_404(Villa, Q(slug=slug) & ~Q(status='h') & ~Q(category__status='h'))
        }
        return render(request, "wooden/single-villa.html", context)
    else:
        context = {
            'villa': get_object_or_404(Villa, slug=slug, status='p', category__status='p')
        }
        Villa.objects.viewsPlus(slug=slug)
        return render(request, "wooden/single-villa.html", context)

    return error_404_view()

def listProduct(request, slug):
    if request.user.is_authenticated:
        context = {
            'cate': get_object_or_404(Category, Q(slug=slug) & Q(typeCategory='p') & ~Q(status='h')),
            'list': Product.objects
                    .order_by('?')
                    .filter(Q(category=get_object_or_404(Category.objects.only('id'), slug=slug).id) & ~Q(status='h'))
                    .only('slug', 'code', 'title', 'thumbnail')[:8],
        }
        return render(request, "wooden/list-product.html", context)
    else:
        context = {
            'cate': get_object_or_404(Category, slug=slug, typeCategory='p', status='p'),
            'list': Product.objects
                    .order_by('?')
                    .filter(category=get_object_or_404(Category.objects.only('id'), slug=slug).id, status='p')
                    .only('slug', 'code', 'title', 'thumbnail')[:8],
        }
        Category.objects.viewsPlus(slug=slug)
        return render(request, "wooden/list-product.html", context)

    return error_404_view()


def allProduct(request, slug):
    if request.user.is_authenticated:
        products = Product.objects.filter(Q(category=get_object_or_404(Category.objects.only('slug'), slug=slug).id) & ~Q(status='h'))\
            .only('slug', 'title', 'code', 'thumbnail',)
        paginator = Paginator(products, 10)
        page_number = request.GET.get('page')
        list_product = paginator.get_page(page_number)

        context = {
            'cate': get_object_or_404(Category.objects.only('title'), Q(slug=slug) & Q(typeCategory='p') & ~Q(status='h')),
            'list': list_product,
        }
        return render(request, "wooden/all-product.html", context)
    else:
        products = Product.objects.filter(category=get_object_or_404(Category.objects.only('slug'), slug=slug).id, status='p')\
            .only('slug', 'title', 'code', 'thumbnail',)
        paginator = Paginator(products, 10)
        page_number = request.GET.get('page')
        list_product = paginator.get_page(page_number)

        context = {
            'cate': get_object_or_404(Category.objects.only('title'), slug=slug, typeCategory='p', status='p'),
            'list': list_product,
        }
        return render(request, "wooden/all-product.html", context)
    return error_404_view()

def singeProduct(request, slug):
    if request.user.is_authenticated:
        context = {
            'product': get_object_or_404(Product, Q(slug=slug) & ~Q(status='h') & ~Q(category__status='h'))
        }
        return render(request, "wooden/single-product.html", context)
    else:
        context = {
            'product': get_object_or_404(Product, slug=slug, status='p', category__status='p')
        }

        Product.objects.viewsPlus(slug=slug)
        return render(request, "wooden/single-product.html", context)
    return error_404_view()

# نمونه کار
def portfolio(request):
    if request.user.is_authenticated:
        context = {
            'list': Portfolio.objects.filter(~Q(status='h')).only('slug', 'title', 'city', 'thumbnail'),
        }
        return render(request, "wooden/portfolios.html", context)
    else:
        context = {
            'list': Portfolio.objects.filter(Q(status='p')).only('slug', 'title', 'city', 'thumbnail'),
        }

        return render(request, "wooden/portfolios.html", context)
    return error_404_view()


def singlePortfolio(request, slug):
    if request.user.is_authenticated:
        context = {
            'portfolio': get_object_or_404(Portfolio, Q(slug=slug) & ~Q(status='h'))
        }
        return render(request, "wooden/single-portfolio.html", context)
    else:
        context = {
            'portfolio': get_object_or_404(Portfolio, slug=slug, status='p')
        }
        Portfolio.objects.viewsPlus(slug=slug)
        return render(request, "wooden/single-portfolio.html", context)

    return error_404_view()


# طرح ها
def plans(request):
    if request.user.is_authenticated:
        context = {
            'category': Category.objects.filter(~Q(status='h')).only('id', 'title', 'typeCategory'),
            'villas': Villa.objects.filter(~Q(status='h')).only('slug', 'title', 'thumbnail'),
            'product': Product.objects.filter(~Q(status='h')).only('slug', 'code', 'thumbnail'),
            'portfolio': Portfolio.objects.filter(~Q(status='h')).only('slug', 'city', 'thumbnail'),
        }
        return render(request, "wooden/plans.html", context)
    else:
        context = {
            'category': Category.objects.filter(status='p').only('id', 'title', 'typeCategory'),
            'villas': Villa.objects.filter(status='p').only('slug', 'title', 'thumbnail'),
            'product': Product.objects.filter(status='p').only('slug', 'code', 'thumbnail'),
            'portfolio': Portfolio.objects.filter(status='p').only('slug', 'city', 'thumbnail'),
        }
        return render(request, "wooden/plans.html", context)
    return error_404_view()

# پرسش ها
def helps(request):
    if request.user.is_authenticated:
        context = {
            'list': Help.objects.filter(~Q(status='h')).only('slug', 'title', 'thumbnail'),
        }
        return render(request, "wooden/helps.html", context)
    else:
        context = {
            'list': Help.objects.filter(status='p').only('slug', 'title', 'thumbnail'),
        }
        return render(request, "wooden/helps.html", context)
    return error_404_view()

def help(request, slug):
    if request.user.is_authenticated:
        context = {
            'help': get_object_or_404(Help.objects.filter(Q(slug=slug) & ~Q(status='h')).only('slug', 'title', 'body')),
        }
        return render(request, "wooden/single-help.html", context)
    else:

        context = {
            'help': get_object_or_404(Help.objects.only('slug', 'title', 'body'), slug=slug, status='p'),
        }
        return render(request, "wooden/single-help.html", context)
    return error_404_view()


def search(request):
    if request.method == 'GET':
        search_item = request.GET.get('q')
        submitbutton = request.GET.get('submit')
    if search_item:
        context = {
            'cate': Category.objects.filter(Q(title__icontains = search_item) & Q(status = 'p')),
            'villas': Villa.objects.filter(Q(Q(title__icontains=search_item) | Q(code__icontains=search_item)) & Q(status='p')),
            'products':Product.objects.filter(Q(Q(title__icontains=search_item) | Q(code__icontains=search_item)) & Q(status='p')),
            'portfolios': Portfolio.objects.filter(Q(Q(title__icontains=search_item) | Q(city__icontains=search_item)) & Q(status='p')),
            'submitbutton': submitbutton
        }
        return render(request, "wooden/search.html", context)
    else:
        return render(request, "wooden/search.html")


