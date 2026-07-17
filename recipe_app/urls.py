from django.urls import path
from .views import home, recipes, about, contact , submitContact

app_name = "recipe_app"

urlpatterns = [
    path("", home, name="home"),
     path("recipes/", recipes, name="recipes"),
    path("about/", about, name="about"),
    path("contact/", contact, name="contact"),
    path('contact-submit/', submitContact, name= 'submitContact')
    
]