from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.reverse import reverse
from . import views

# API root view for /api/ endpoint
@api_view(['GET'])
def api_root(request):
    return Response({
        'app': 'Chats API',
        'available_endpoints': {
            'conversations': {
                'url': reverse('conversation-list', request=request),
                'methods': ['GET', 'POST']
            },
            'messages': {
                'url': reverse('message-list', request=request),
                'methods': ['GET', 'POST']
            },
            'authentication': {
                'token_obtain': reverse('token_obtain_pair', request=request),
                'token_refresh': reverse('token_refresh', request=request)
            }
        },
        'links': {
            'admin_panel': 'http://' + request.get_host() + '/admin/',
            'api_documentation': 'http://' + request.get_host() + '/api/',
            'browsable_api_login': 'http://' + request.get_host() + '/api-auth/login/'
        }
    })

# Create router and register viewsets
router = DefaultRouter()
router.register(r'conversations', views.ConversationViewSet, basename='conversation')
router.register(r'messages', views.MessageViewSet, basename='message')

urlpatterns = [
    # /api/ - shows API documentation with links
    path('', api_root, name='api-root'),
    
    # Include router URLs
    path('', include(router.urls)),
]