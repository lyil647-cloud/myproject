from django.shortcuts import render
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets
from rest_framework.decorators import action
from .models import BlogPost
from .serializers import BlogPostSerializer



class BlogPostViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated] 
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    @action(detail=True, methods=['post'])
    def like(self, request, pk=None):
        blogpost = self.get_object()

        return Response({'status': 'blog post liked'})

