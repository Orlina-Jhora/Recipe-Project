from django.contrib import admin
from .models import Contact
from django.contrib import admin
from .models import (SiteSetting, HeroSection, Category, Recipe, AboutPage, Feature, ContactInfo, Contact,)

admin.site.register(SiteSetting)
admin.site.register(HeroSection)
admin.site.register(Category)
admin.site.register(Recipe)
admin.site.register(AboutPage)
admin.site.register(Feature)
admin.site.register(ContactInfo)


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display= ("id", "your_name" , "email")
    search_fields = ("email" , "your_name")
    list_display_links = ("id", "your_name")


