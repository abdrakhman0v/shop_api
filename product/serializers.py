from rest_framework.serializers import ModelSerializer
from .models import Product, Category
from .tasks import func


class CategorySerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'


class ProductSerializer(ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        func.delay()
        repr['category'] = CategorySerializer(instance=instance.category).data
        repr['likes'] = instance.likes.all().count()
        return repr

    def create(self, validated_data):
        validated_data['user'] = self.context.get('request').user
        return super().create(validated_data)
    

