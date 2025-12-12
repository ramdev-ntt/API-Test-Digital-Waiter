from django.shortcuts import render
from rest_framework import viewsets
from .models import Restaurant, MenuItem, Order
from .serializers import RestaurantSerializer, MenuItemSerializer, OrderSerializer

# 1. Standard View to serve the Single Page App (SPA)
def index(request):
    return render(request, 'restaurant/index.html')

# 2. API ViewSets
class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer

class MenuItemViewSet(viewsets.ModelViewSet):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    # CRITICAL: Allow filtering by restaurant ID
    # URL: /api/menu/?restaurant=1
    def get_queryset(self):
        queryset = MenuItem.objects.all()
        restaurant_id = self.request.query_params.get('restaurant')
        if restaurant_id:
            queryset = queryset.filter(restaurant_id=restaurant_id)
        return queryset

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    
    # Auto-calculate total on the server side
    def perform_create(self, serializer):
        items = serializer.validated_data.get('items')
        total = sum(item.price for item in items)
        serializer.save(total_price=total)