from django.db import models
from django.core.exceptions import ValidationError


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="site/", blank=True, null=True)
    footer_text = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name


class HeroSection(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.TextField()
    button_text = models.CharField(max_length=50)
    button_url = models.CharField(max_length=200)
    image = models.ImageField(upload_to="hero/", blank=True, null=True)

    def __str__(self):
        return self.title


class Category(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="categories/", blank=True, null=True)

    def __str__(self):
        return self.name


class Recipe(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="recipes/")
    description = models.TextField()
    ingredients = models.TextField()
    instructions = models.TextField()
    cooking_time = models.PositiveIntegerField(help_text="Minutes")

    featured = models.BooleanField(default=False)
    popular = models.BooleanField(default=False)
    latest = models.BooleanField(default=True)

    def __str__(self):
        return self.title

class RecipePage(models.Model):
    hero_title = models.CharField(max_length=200)
    hero_subtitle = models.TextField()
    hero_image = models.ImageField(upload_to="recipe_page/", blank=True, null=True)

    def __str__(self):
        return "Recipes Page"
        
class AboutPage(models.Model):
    hero_title = models.CharField(max_length=200)
    hero_description = models.TextField()

    about_title = models.CharField(max_length=200)
    about_description = models.TextField()
    about_image = models.ImageField(upload_to="about/")

    mission = models.TextField()
    vision = models.TextField()

    def __str__(self):
        return "About Page"


class Feature(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50)

    def __str__(self):
        return self.title


class ContactInfo(models.Model):
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    address = models.TextField()

    facebook = models.URLField(blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)

    def __str__(self):
        return self.email

class Contact(models.Model):
    your_name = models.CharField(max_length=200)
    email = models.EmailField(max_length=255)
    subject = models.TextField()
    message = models.TextField()

    def _str_(self):
        return f"{self.your_name}"
    
    def save(self, *args, **keywords):
        if not self.your_name:
            raise ValidationError("Please Enter Your Name")
        super().save(*args, **keywords)

    class Meta:
        db_table = "contacts"
