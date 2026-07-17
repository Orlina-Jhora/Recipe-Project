from .models import SiteSetting

def site_settings(request):
    return {
        "settings": SiteSetting.objects.first()
    }