from rest_framework import serializers
from .models import Restaurant, MenuItem, Order

# 1. Restaurant Serializer
class RestaurantSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurant
        fields = '__all__'

# 2. Menu Item Serializer
class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['id', 'name', 'price', 'is_available', 'restaurant']

# 3. Order Serializer
class OrderSerializer(serializers.ModelSerializer):
    # We want to see the item details, not just IDs, when reading
    items_details = MenuItemSerializer(source='items', many=True, read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'restaurant', 'items', 'items_details', 'total_price', 'created_at']