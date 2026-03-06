from rest_framework import serializers
from .models import Category,Product,Review 
from rest_framework.exceptions import ValidationError
from common.validators import validate_age


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = 'name'.split()
        


class CategoryDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'




class ProductListSerializer(serializers.ModelSerializer):
    reviews = serializers.SerializerMethodField()
    class Meta:
        model = Product
        fields = 'title description category reviews'.split()  



class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'




class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = 'text product stars'.split()



class ReviewDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'



class CategoryValidateSerializer(serializers.Serializer):
    name = serializers.CharField(required=True, max_length=50, min_length=10)



class ProductValidateSerializer(serializers.Serializer):
    title = serializers.CharField(required=True, max_length=50, min_length=10)
    description= serializers.CharField(required=False)
    price = serializers.DecimalField(required=True, max_digits=7, decimal_places=2, min_value=1)
    category_id = serializers.IntegerField(required=True, min_value=1)
    

    def validate_category_id(self, category_id):
        try:
            Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            raise ValidationError('Category does not exist')
        return category_id


    def validate(self, attrs):
        user = self.context["request"].user
        validate_age(user) 
        return attrs
    
    
    
class ReviewValidateSerializer(serializers.Serializer):
   text = serializers.CharField(required=True, min_length=10)
   stars =serializers.IntegerField(required=True,min_value=1, max_value=5)
   product_id = serializers.IntegerField(required=True) 


   def validate_product_id(self, product_id):
        try:
            Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            raise ValidationError('Product does not exist')
        return product_id