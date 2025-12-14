from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.http import JsonResponse
from django.views.decorators.http import require_GET

# Simple view for root URL
@require_GET
def home_view(request):
    base_url = f"http://{request.get_host()}"
    return JsonResponse({
        'app': 'Messaging App API',
        'version': '1.0',
        'documentation': f'{base_url}/api/',
        'endpoints': {
            'root': f'{base_url}/',
            'api_root': f'{base_url}/api/',
            'admin_panel': f'{base_url}/admin/',
            'jwt_token_obtain': f'{base_url}/api/token/',
            'jwt_token_refresh': f'{base_url}/api/token/refresh/',
            'conversations_list': f'{base_url}/api/conversations/',
            'messages_list': f'{base_url}/api/messages/',
            'drf_browsable_auth_login': f'{base_url}/api-auth/login/',
            'drf_browsable_auth_logout': f'{base_url}/api-auth/logout/'
        },
        'authentication': 'JWT required for API endpoints. Use /api/token/ to obtain token.',
        'status': 'API is running'
    })

# View for api-auth root
@require_GET
def api_auth_root(request):
    return JsonResponse({
        'message': 'Django REST Framework Browsable API Authentication',
        'available_endpoints': {
            'login': '/api-auth/login/',
            'logout': '/api-auth/logout/'
        },
        'note': 'These endpoints are for the DRF browsable API interface. Use /api/token/ for JWT authentication.'
    })

urlpatterns = [
    # Root URL - shows welcome message with all endpoints
    path('', home_view, name='home'),
    
    # Admin panel
    path('admin/', admin.site.urls),
    
    # JWT Authentication endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    # Main API endpoints (from chats app)
    path('api/', include('chats.urls')),
    
    # DRF browsable API authentication
    path('api-auth/', api_auth_root, name='api-auth-root'),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]