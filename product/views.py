from .models import Category,Product,Review 
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from common.permissions import IsOwner, IsAnonymous, CanEditSomeTime, IsModerator
from .serializers import (CategoryListSerializer,CategoryDetailSerializer,
    ProductListSerializer,ProductDetailSerializer,
    ReviewListSerializer,ReviewDetailSerializer)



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





