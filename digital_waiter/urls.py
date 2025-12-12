from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from restaurant.views import RestaurantViewSet, MenuItemViewSet, OrderViewSet, index

# API Router
router = DefaultRouter()
router.register(r'restaurants', RestaurantViewSet)
router.register(r'menu', MenuItemViewSet)
router.register(r'orders', OrderViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)), # The Data Engine
    path('', index, name='home'),       # The JavaScript App
]