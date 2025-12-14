from django.http import JsonResponse
from django.views.generic import TemplateView

def api_root(request):
    return JsonResponse({
        'message': 'Welcome to Messaging App API',
        'endpoints': {
            'admin': '/admin/',
            'api_docs': '/api/',
            'obtain_token': '/api/token/',
            'refresh_token': '/api/token/refresh/',
        }
    })

# Or using TemplateView for HTML response
class HomeView(TemplateView):
    template_name = 'home.html'