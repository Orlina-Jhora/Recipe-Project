from django.shortcuts import render, redirect
from .models import (SiteSetting, HeroSection, Category, Recipe, RecipePage, AboutPage, Feature, ContactInfo, Contact, )


def home(request):
    context = {
        "settings": SiteSetting.objects.first(),
        "hero": HeroSection.objects.first(),
        "categories": Category.objects.all(),
        "featured_recipes": Recipe.objects.filter(featured=True),
        "latest_recipes": Recipe.objects.filter(latest=True)[:6],
        "popular_recipes": Recipe.objects.filter(popular=True)[:6],
    }
    return render(request, "pages/home/index.html", context)


def recipes(request):

    category = request.GET.get("category")
    search = request.GET.get("search")

    recipes = Recipe.objects.all()
    selected_category = None
    if category:
        recipes = recipes.filter(category__id=category)
        selected_category = Category.objects.get(pk=category)

    if search:
        recipes = recipes.filter(title__icontains=search)

    context = {
        "hero": RecipePage.objects.first(),
        "settings": SiteSetting.objects.first(),
        "categories": Category.objects.all(),
        "selected_category": selected_category,
        "recipes": recipes,
        "featured_recipes": Recipe.objects.filter(featured=True),
        "popular_recipes": Recipe.objects.filter(popular=True),
        "latest_recipes": Recipe.objects.filter(latest=True),
    }
    return render(request, "pages/recipes/recipes.html", context)


def about(request):

    context = {
        "settings": SiteSetting.objects.first(),
        "about": AboutPage.objects.first(),
        "features": Feature.objects.all(),
    }

    return render(request, "pages/about/about.html", context)


def contact(request):

    context = {
        "settings": SiteSetting.objects.first(),
        "contact_info": ContactInfo.objects.first(),
    }

    return render(request, "pages/contact/contact.html", context)


def submitContact(request):

    if request.method == "POST":

        Contact.objects.create(
            your_name=request.POST.get("your_name"),
            email=request.POST.get("email"),
            subject=request.POST.get("subject"),
            message=request.POST.get("message"),
        )

    return redirect("recipe_app:contact")