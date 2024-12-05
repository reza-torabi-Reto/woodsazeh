from django import forms
from .models import Message, Category, PhotoVilla, PhotoProduct


class AddMessageForm(forms.ModelForm):

    def __init__(self, *args, **kwargs):
        super(AddMessageForm, self).__init__(*args, **kwargs)
        self.fields['title'].widget.attrs['placeholder'] = 'نام خود را وارد کنید'
        self.fields['email'].widget.attrs['placeholder'] = 'رایانامه خود را وارد کنید'
        self.fields['phone'].widget.attrs['placeholder'] = 'شماره تماس خود را وارد کنید'
        self.fields['body'].widget.attrs['placeholder'] = 'پیام خود را وارد کنید'

    class Meta:
        fields = ['title', 'body', 'email', 'phone']
        model = Message


class VillaImageForm(forms.ModelForm):
    class Meta:
        model = PhotoVilla
        fields = ['photo']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['photo'].widget.attrs.update({'multiple': 'multiple'})

    def save(self, commit=True):
        # به ابجکت ویلا دسترسی پیدا کنید
        villa_instance = self.instance.id_villa  # به ویلا فعلی دسترسی پیدا کنید
        instances = []
        images = self.files.getlist('villas-0-photo')

        # ذخیره کردن هر تصویر
        for image in images:
            instance = PhotoVilla(id_villa=villa_instance, photo=image)  # با استفاده از ویلا فعلی
            if commit:
                instance.save()
            instances.append(instance)
        # return instances  # اگر چندین ابجکت ذخیره کردید، آن‌ها را بازگردانید
        return villa_instance



class ProductImageForm(forms.ModelForm):
    class Meta:
        model = PhotoProduct
        fields = ['photo']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['photo'].widget.attrs.update({'multiple': 'multiple'})
    def save(self, commit=True):
        # به ابجکت ویلا دسترسی پیدا کنید
        procuct_instance = self.instance.id_product  # به ویلا فعلی دسترسی پیدا کنید
        instances = []
        images = self.files.getlist('products-0-photo')
        # ذخیره کردن هر تصویر
        for image in images:
            instance = PhotoProduct(id_product=procuct_instance, photo=image)  # با استفاده از ویلا فعلی
            if commit:
                instance.save()
            instances.append(instance)
        return procuct_instance