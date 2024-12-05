from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.html import format_html
from ckeditor_uploader.fields import RichTextUploadingField
from extensions.utils import jalali_canvert
from django_resized import ResizedImageField
import uuid
import os
from django.db.models import F

defualt_body = """
    لورم ایپسوم متن ساختگی با تولید سادگی نامفهوم از صنعت چاپ و با استفاده از طراحان گرافیک است. چاپگرها و متون بلکه روزنامه و مجله در ستون و سطرآنچنان که لازم است و برای شرایط فعلی تکنولوژی مورد نیاز و کاربردهای متنوع با هدف بهبود ابزارهای کاربردی می باشد. کتابهای زیادی در شصت و سه درصد گذشته، حال و آینده شناخت فراوان جامعه و متخصصان را می طلبد تا با نرم افزارها شناخت بیشتری را برای طراحان رایانه ای علی الخصوص طراحان خلاقی و فرهنگ پیشرو در زبان فارسی ایجاد کرد. در این صورت می توان امید داشت که تمام و دشواری موجود در ارائه راهکارها و شرایط سخت تایپ به پایان رسد وزمان مورد نیاز شامل حروفچینی دستاوردهای اصلی و جوابگوی سوالات پیوسته اهل دنیای موجود طراحی اساسا مورد استفاده قرار گیرد.

"""

class MyManager(models.Manager):

    def listVilla(self):
        return self.filter(typeCategory='v')

    def listProduct(self):
        return self.filter(typeCategory='p')

    def viewsPlus(self, slug):
        self.filter(slug=slug).update(views=F('views') +1)

    # def countUsers(self):
    #     return IpAddress.objects.all().count()



class Category(models.Model):
    CATE_CHOISE = (
        ('v', 'ویلای چوبی'),
        ('p', 'محصولات چوبی'),
    )
    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('d', 'پیشنمایش'),
        ('h', 'پنهان'),
    )

    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    slug = models.SlugField(max_length=100, unique=True,allow_unicode=True, verbose_name='نامک')
    parentCategory = models.BooleanField(verbose_name='دسته پدر')
    typeCategory = models.CharField(max_length=1, choices=CATE_CHOISE, verbose_name='نوع سازه')
    title = models.CharField(max_length=70, unique=True, verbose_name='سرنام')
    keywords = models.CharField(max_length=500,blank=True, null=True, verbose_name='کلمات کلیدی')
    description = models.TextField(blank=True, max_length=170, verbose_name='توضیحات برای سئو')
    body = RichTextUploadingField(blank=True, verbose_name='نوشتار', default= defualt_body)
    order = models.IntegerField(default=0, verbose_name='چیدمان')
    views = models.IntegerField(null=True, blank=True, default=0,  verbose_name='شمار بازدیدها')

    def field_category(self):
        return self.objects.filter(typeCategory='v')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'دسته‌بندی'
        verbose_name_plural = 'دسته‌بندی‌ها'
        ordering = ['order', 'typeCategory']

    objects = MyManager()

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/category/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

    def show_button(self):
        if self.typeCategory == 'v' and self.status != 'h':
            return format_html("<a href='/category-wooden-villa/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        elif self.typeCategory == 'p' and self.status != 'h':
            return format_html("<a href='/category-wooden-product/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        else:
            return '-'

    show_button.short_description = ''

    def get_absolute_url(self):
        if self.typeCategory == 'v':
            return  reverse('villas',  args=[str(self.slug)])
        else:
            return  reverse('products',  args=[str(self.slug)])

# ویلاها
class Villa(models.Model):
    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/thumbnails/', filename)

    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('d', 'پیشنمایش'),
        ('h', 'پنهان'),
    )
    defualt_body = """
        لورم ایپسوم متن ساختگی با تولید سادگی نامفهوم از صنعت چاپ و با استفاده از طراحان گرافیک است. چاپگرها و متون بلکه روزنامه و مجله در ستون و سطرآنچنان که لازم است و برای شرایط فعلی تکنولوژی مورد نیاز و کاربردهای متنوع با هدف بهبود ابزارهای کاربردی می باشد. کتابهای زیادی در شصت و سه درصد گذشته، حال و آینده شناخت فراوان جامعه و متخصصان را می طلبد تا با نرم افزارها شناخت بیشتری را برای طراحان رایانه ای علی الخصوص طراحان خلاقی و فرهنگ پیشرو در زبان فارسی ایجاد کرد. در این صورت می توان امید داشت که تمام و دشواری موجود در ارائه راهکارها و شرایط سخت تایپ به پایان رسد وزمان مورد نیاز شامل حروفچینی دستاوردهای اصلی و جوابگوی سوالات پیوسته اهل دنیای موجود طراحی اساسا مورد استفاده قرار گیرد.

    """
    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    slug = models.SlugField(unique=True,allow_unicode=True , verbose_name='نامک')
    category = models.ForeignKey(Category, null=True, on_delete=models.CASCADE, limit_choices_to={'typeCategory': 'v'}
                                 , related_name='villas', verbose_name='دسته')
    code = models.CharField(max_length=20, unique=True, verbose_name='کد ویلا')
    title = models.CharField(max_length=70, verbose_name='سرنام')
    keywords = models.CharField(max_length=500,blank=True, null=True, verbose_name='کلمات کلیدی')
    description = models.TextField(blank=True, max_length=170, verbose_name='توضیحات برای سئو')
    body = RichTextUploadingField(blank=True, verbose_name='نوشتار' , default= defualt_body)
    duration = models.CharField(max_length=50, verbose_name='مدت زمان اجرا')
    thumbnail = ResizedImageField(upload_to=get_file_path,size=[306,260], quality=75, verbose_name='فرتور')
    publish = models.DateTimeField(default=timezone.now, verbose_name='تاریخ نمایش')
    created = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')
    service = models.IntegerField(verbose_name='شمار سرویس‌ها')
    bed = models.IntegerField(verbose_name='شمار اتاق خواب‌ها')
    area = models.CharField(max_length=20, verbose_name='متراژ')
    views = models.IntegerField(null=True, blank=True, default=0,  verbose_name='شمار بازدیدها')

    def __str__(self):
        return self.title


    # def villaCat(self):
    #     return self.category.objects.filter(typeCategory='v').all()
    # villaCat.short_description = 'دسته بندی'

    def jCreated(self):
        return jalali_canvert(self.created)
    jCreated.short_description = 'تاریخ ایجاد'

    def thumbnail_tag(self):
        return format_html(
            "<img style='width:100px; height:50px;border-radius:5px;' src='{}'>".format(self.thumbnail.url))
    thumbnail_tag.short_description = 'نمایه'

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/villa/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

    def show_button(self):
        if self.status != 'h':
            return format_html("<a href='/wooden-villa/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        else:
            return '-'
    show_button.short_description = ''

    def get_absolute_url(self):
        return reverse('singlevilla', args=[str(self.slug)])

    class Meta:
        verbose_name = 'سازه های چوبی'
        verbose_name_plural = 'سازه های چوبی'
        ordering = ['-publish']

    objects = MyManager()

class PhotoVilla(models.Model):

    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/villas/', filename)

    id_villa = models.ForeignKey(Villa, null=True, on_delete=models.CASCADE, related_name='villas',
                                 verbose_name='سازه چوبی')
    photo = ResizedImageField(upload_to=get_file_path, size=[1800,1300], verbose_name='فرتور')


# محصولات
class Product(models.Model):

    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/thumbnails/', filename)

    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('d', 'پیشنمایش'),
        ('h', 'پنهان'),
    )

    defualt_body = """
        لورم ایپسوم متن ساختگی با تولید سادگی نامفهوم از صنعت چاپ و با استفاده از طراحان گرافیک است. چاپگرها و متون بلکه روزنامه و مجله در ستون و سطرآنچنان که لازم است و برای شرایط فعلی تکنولوژی مورد نیاز و کاربردهای متنوع با هدف بهبود ابزارهای کاربردی می باشد. کتابهای زیادی در شصت و سه درصد گذشته، حال و آینده شناخت فراوان جامعه و متخصصان را می طلبد تا با نرم افزارها شناخت بیشتری را برای طراحان رایانه ای علی الخصوص طراحان خلاقی و فرهنگ پیشرو در زبان فارسی ایجاد کرد. در این صورت می توان امید داشت که تمام و دشواری موجود در ارائه راهکارها و شرایط سخت تایپ به پایان رسد وزمان مورد نیاز شامل حروفچینی دستاوردهای اصلی و جوابگوی سوالات پیوسته اهل دنیای موجود طراحی اساسا مورد استفاده قرار گیرد.

    """
    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='نامک')
    category = models.ForeignKey(Category, null=True, on_delete=models.CASCADE, related_name='producs',
                                 limit_choices_to={'typeCategory': 'p'} ,verbose_name='دسته')
    code = models.CharField(max_length=20, unique=True, verbose_name='کد محصول')
    title = models.CharField(max_length=70, verbose_name='سرنام')
    keywords = models.CharField(max_length=500,blank=True, null=True, verbose_name='کلمات کلیدی')
    roof = models.CharField(max_length=50, verbose_name='نوع سقف')
    body = RichTextUploadingField(blank=True, verbose_name='نوشتار', default= defualt_body)
    description = models.TextField(blank=True, max_length=170, verbose_name='توضیحات برای سئو')
    duration = models.CharField(max_length=50, verbose_name='مدت زمان اجرا')
    thumbnail = ResizedImageField(upload_to=get_file_path,size=[306,260], quality=75, verbose_name='فرتور')
    publish = models.DateTimeField(default=timezone.now, verbose_name='تاریخ نمایش')
    created = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')
    height = models.CharField(max_length=20, verbose_name='ارتفاع')
    width = models.CharField(max_length=20, verbose_name='عرض')
    length = models.CharField(max_length=20, verbose_name='طول')
    weight = models.CharField(max_length=20, verbose_name='وزن')
    wall = models.CharField(max_length=20, verbose_name='متراژ')
    url_shop = models.CharField(max_length=500, blank=True, null=True , verbose_name='نشانی فروش محصول')
    views = models.IntegerField(null=True, blank=True, default=0,  verbose_name='شمار بازدیدها')

    def __str__(self):
        return self.title

    def jCreated(self):
        return jalali_canvert(self.created)
    jCreated.short_description = 'تاریخ ایجاد'

    def thumbnail_tag(self):
        return format_html(
            "<img style='width:100px; height:50px;border-radius:5px;' src='{}'>".format(self.thumbnail.url))
    thumbnail_tag.short_description = 'نمایه'

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/product/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

    def show_button(self):
        if self.status != 'h':
            return format_html("<a href='/wooden-product/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        else:
            return  '-'
    show_button.short_description = ''

    def get_absolute_url(self):
        return reverse('singleproduct', args=[str(self.slug)])

    class Meta:
        verbose_name = 'محصولات چوبی'
        verbose_name_plural = 'محصولات چوبی'
        ordering = ['-publish']


    objects = MyManager()

class PhotoProduct(models.Model):
    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/products/', filename)

    id_product = models.ForeignKey(Product, null=True, on_delete=models.CASCADE, related_name='products',
                                   verbose_name='محصول چوبی')
    photo = ResizedImageField(upload_to=get_file_path, size=[1800,1300], verbose_name='فرتور')


# نمونه کارها
class Portfolio(models.Model):

    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/thumbnails/', filename)

    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('d', 'پیشنمایش'),
        ('h', 'پنهان'),
    )
    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='نامک')
    title = models.CharField(max_length=70, verbose_name='سرنام')
    keywords = models.CharField(max_length=500,blank=True, null=True, verbose_name='کلمات کلیدی')
    city = models.CharField(max_length=50, verbose_name='شهر')
    bed = models.IntegerField(verbose_name='شمار اتاق خواب ها')
    service = models.IntegerField(verbose_name='شمار سرویس‌ها')
    area = models.CharField(max_length=20, verbose_name='متراژ')
    # thumbnail = models.ImageField(upload_to=get_file_path, verbose_name='فرتور')
    thumbnail = ResizedImageField(upload_to=get_file_path,size=[306,260],quality=75, verbose_name='فرتور')
    publish = models.DateTimeField(default=timezone.now, verbose_name='تاریخ نمایش')
    created = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ ایجاد')
    updated = models.DateTimeField(auto_now=True, verbose_name='تاریخ ویرایش')
    views = models.IntegerField(null=True, blank=True, default=0, verbose_name='شمار بازدیدها')

    def __str__(self):
        return self.title

    def jCreated(self):
        return jalali_canvert(self.created)
    jCreated.short_description = 'تاریخ ایجاد'

    def thumbnail_tag(self):
        return format_html(
            "<img style='width:100px; height:50px;border-radius:5px;' src='{}'>".format(self.thumbnail.url))

    thumbnail_tag.short_description = 'نمایه'

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/portfolio/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

    def show_button(self):
        if self.status != 'h':
            return format_html("<a href='/portfolio/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        else:
            return ''
    show_button.short_description = ''

    def get_absolute_url(self):
        return reverse('portfolio', args=[str(self.slug)])

    objects = MyManager()

    class Meta:
        verbose_name = 'نمونه کار'
        verbose_name_plural = 'نمونه کارها'
        ordering = ['-publish']


class PhotoPortfolio(models.Model):
    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/Portfolio/', filename)

    id_Portfolio = models.ForeignKey(Portfolio, null=True, on_delete=models.CASCADE, related_name='portfolios',
                                     verbose_name='نمونه کارها')
    photo = ResizedImageField(upload_to=get_file_path, size=[1800,1300], verbose_name='فرتور')


# سوالات
class Help(models.Model):
    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/helps/', filename)

    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('d', 'پیشنمایش'),
        ('h', 'پنهان'),
    )
    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='نامک')
    title = models.CharField(max_length=50, verbose_name='سرنام')
    body = RichTextUploadingField(blank=True, verbose_name='نوشتار', default= defualt_body)
    # thumbnail = models.ImageField(upload_to=get_file_path, verbose_name='فرتور')
    thumbnail = ResizedImageField(upload_to=get_file_path, size=[200,150], verbose_name='فرتور')
    def thumbnail_tag(self):
        return format_html(
            "<img style='width:100px; height:50px;border-radius:5px;' src='{}'>".format(self.thumbnail.url))

    thumbnail_tag.short_description = 'نمایه'

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/help/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

    def show_button(self):
        if self.status != 'h':
            return format_html("<a href='/help/{}' target='_blank'>نمایش/پیشنمایش</a>".format(self.slug))
        else:
            return '-'
    show_button.short_description = ''

    def get_absolute_url(self):
        return reverse('help', args=[str(self.slug)])

    class Meta:
        verbose_name = 'پرسش های متداول'
        verbose_name_plural = 'پرسش های متداول'


# پیام ها
from django.core.validators import RegexValidator

class Message(models.Model):
    title = models.CharField(max_length=70, verbose_name='سرنام')
    body = models.TextField(verbose_name='پیام')
    email = models.EmailField(verbose_name='رایانامه')
    phone = models.CharField(max_length=12, verbose_name='شماره تماس',
        validators=[RegexValidator(regex='^[0-9]', message="برای درج شماره تماس لطفا فقط عدد وارد کنید"),],)
    is_ready = models.BooleanField(default=False, verbose_name='خوانده شده')
    created = models.DateTimeField(auto_now_add=True, verbose_name='تاریخ درج پیام')
    def __str__(self):
        return self.title


    class Meta:
        verbose_name = 'بخش پیام ها'
        verbose_name_plural = 'بخش پیام ها'

    def jCreated(self):
        return jalali_canvert(self.created)
    jCreated.short_description = 'تاریخ درج پیام'

    def delete_button(self):
        return format_html('<a class="btn" href="/admin/wooden/message/{}/delete/">حذف</a>', self.id)

    delete_button.short_description = ''

class IpAddress(models.Model):
    ip_address = models.GenericIPAddressField(verbose_name='شمار کاربران')

    def __str__(self):
        return self.ip_address

class Settings(models.Model):

    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/site/', filename)

    STATUS_CHOISE = (
        ('p', 'نمایش'),
        ('h', 'پنهان'),
    )
    status = models.CharField(max_length=1, choices=STATUS_CHOISE, verbose_name='وضعیت')
    title = models.CharField(default='عنوان تارنما', max_length=70, verbose_name='سرنام تارنما')
    keywords = models.CharField(max_length=500,blank=True, null=True, verbose_name='کلمات کلیدی')
    description = models.TextField(default='توضیحات تارنما', max_length=170, verbose_name='توضیحات تارنما برای سئو')
    about = models.TextField(max_length=800, verbose_name='توضیحات پاصفحه')
    logo_hdr = ResizedImageField(upload_to=get_file_path, size=[180,150], force_format='PNG', verbose_name='لوگوی سرصفحه')
    logo_ftr = ResizedImageField(upload_to=get_file_path, size=[180,150], force_format='PNG',  verbose_name='لوگوی پاصفحه')
    five_icon = ResizedImageField(upload_to=get_file_path,size=[30,30],verbose_name='آیکون سایت')
    clip = models.FileField(upload_to='clip/', verbose_name='تیزر آگهی')

    def __str__(self):
        return self.title

    def CountUsers(self):
        return IpAddress.objects.all().count()
    CountUsers.short_description = 'شمار کاربران'


    class Meta:
        verbose_name = 'پیکربندی سایت'
        verbose_name_plural = 'پیکربندی سایت'


class PhotoSetting(models.Model):
    def get_file_path(self, filename):
        ext = filename.split('.')[-1]
        filename = "%s.%s" % (uuid.uuid4(), ext)
        return os.path.join('images/Site/', filename)

    id_Setting = models.ForeignKey(Settings, null=True, on_delete=models.CASCADE, related_name='setting',
                                     verbose_name='اسلایدر')
    # photo = models.ImageField(upload_to=get_file_path, verbose_name='فرتور اسلایدر')
    photo = ResizedImageField(upload_to=get_file_path, size=[1800,1300], quality=75,verbose_name='پس زمینه')
