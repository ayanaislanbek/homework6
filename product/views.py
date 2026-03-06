from .models import Category,Product,Review 
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from common.permissions import IsOwner, IsAnonymous, CanEditSomeTime, IsModerator
from common.validators import validate_age
from django.db import transaction
from .serializers import (CategoryListSerializer,CategoryDetailSerializer,
    ProductListSerializer,ProductDetailSerializer,
    ReviewListSerializer,ReviewDetailSerializer, ProductValidateSerializer)


class CategoryListCreateView(ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer


class CategoryDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class=CategoryDetailSerializer
    lookup_field = 'id'


class ProductListCreateView(ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductListSerializer
    permission_classes=[IsOwner | IsAnonymous]
    
    def get_serializer_class(self):
        if self.request.method == "POST":
            return ProductValidateSerializer
        return ProductListSerializer
    
    def create(self, request, *args, **kwargs):
        validate_age(request.user)
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        with transaction.atomic():
            product = Product.objects.create(
                title=serializer.validated_data['title'],
                description=serializer.validated_data['description'],
                price=serializer.validated_data['price'],
                category_id=serializer.validated_data['category'],
                owner=request.user
            )
        return Response(ProductSerializer(product).data, status=status.HTTP_201_CREATED)
    



class ProductDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductDetailSerializer
    lookup_field = "id"
    permission_classes =  [IsOwner , CanEditSomeTime | IsAnonymous | IsModerator]


class ReviewListCreateView(ListCreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializer


class ReviewDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewDetailSerializer
    lookup_field = "id"





