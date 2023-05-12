from rest_framework.generics import ListAPIView
from .models import *
from rest_framework.filters import SearchFilter
from .serializers import *


# Create your views here.
class ProductView(ListAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    filter_backends = [SearchFilter, ]
    search_fields = ['name']
