from django import template
from ..models import Category, Message, Settings, PhotoSetting
# from account.models import MyUser
from django.db.models import Q

register = template.Library()

@register.simple_tag
def title_site():
    _title = Settings.objects.only('title').get(status='p')
    return _title.title

@register.simple_tag
def five_icon_site():
    _icon= Settings.objects.only('five_icon').get(status='p')
    return _icon.five_icon.url


@register.simple_tag
def logo_hdr_site():
    _hdr = Settings.objects.only('logo_hdr').get(status='p')
    return _hdr.logo_hdr.url

@register.inclusion_tag("wooden/partials/footer.html")
def footer_tag():
    _site = Settings.objects.only('about', 'logo_ftr').get(status='p')
    context = {
        'about': _site.about,
        'logo': _site.logo_ftr.url,
    }
    return context


@register.inclusion_tag("wooden/partials/slider-hdr.html")
def slider_hdr():
    context = {
        'slider': PhotoSetting.objects.all()
    }
    return context

@register.inclusion_tag("wooden/partials/category_navbar.html")
def category_right():
    return {
            'allCategory': Category.objects.filter(Q(status='p') | Q(status='d')).only('slug', 'title', 'parentCategory', 'typeCategory')
        }


@register.inclusion_tag("admin/partials/count-new-messages.html")
def count_messages():
    context = {
        'count': str(Message.objects.filter(is_ready=0).count())
    }
    return context
