from rest_framework.serializers import ModelSerializer

from .models import Comment, Favorite
from product.serializers import ProductSerializer

class CommentSerializer(ModelSerializer):
    class Meta:
        model = Comment
        exclude = ('user',)

    def validate(self, attrs):
        super().validate(attrs)
        attrs['user'] = self.context['request'].user
        return attrs

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['product'] = ProductSerializer(instance=instance.product).data
        return repr
    
class FavoriteSerializer(ModelSerializer):
    class Meta:
        model = Favorite
        exclude = ['user']

    def validate(self, attrs):
        super().validate(attrs)
        attrs['user'] = self.context['request'].user
        return attrs

    def to_representation(self, instance):
        repr = super().to_representation(instance)
        repr['product'] = ProductSerializer(instance=instance.product).data
        return repr