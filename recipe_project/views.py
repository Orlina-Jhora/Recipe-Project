from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    context={
        # 'page_title': 'Recipe World',      
    }
    return render(request, template_name='pages/home/index.html', context=context)

def recipes(request):
    context={
        # 'title': 'Recipe Page',
    }
    return render(request, 'pages/recipes/recipes.html', context=context)

def about(request):
    context={
        # 'title': 'About Page',
    }
    return render(request, 'pages/about/about.html', context=context)

def contact(request):
    context={
        # 'title': 'Contact Page',
    }
    return render(request, 'pages/contact/contact.html', context=context)

def submitContact(request):
    if request.method == "POST":
        your_name = request.POST.get("your_name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        print(f"Your name:{your_name}")
        contact = Contact(
        your_name = your_name,
            email = email,
             subject =  subject,
             message = message,
        )
        contact.save()
        return redirect("recipe_app:contact")