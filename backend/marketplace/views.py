from rest_framework import viewsets, permissions
from .models import Product
from .serializers import ProductSerializer
class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    def perform_create(self, serializer):
        if self.request.user.company:
            serializer.save(company=self.request.user.company)
        else:
            raise PermissionError('User has no company set')
