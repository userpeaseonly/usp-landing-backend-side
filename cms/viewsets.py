from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination
from .models import (
    Service, Project, ProjectScreenshot,
    Testimonial, SocialLink, ContactSubmission
)
from .serializers import (
    ServiceSerializer, ProjectSerializer, ProjectScreenshotSerializer,
    TestimonialSerializer, SocialLinkSerializer, ContactSubmissionSerializer
)


class ProjectPagination(PageNumberPagination):
    """Pagination for projects"""
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class ReadOnlyViewSet(viewsets.ReadOnlyModelViewSet):
    """Base read-only ViewSet"""
    pass



class ServiceViewSet(ReadOnlyViewSet):
    """Read-only services"""
    serializer_class = ServiceSerializer
    queryset = Service.objects.filter(active=True).order_by('order')


class ProjectViewSet(viewsets.ReadOnlyModelViewSet):
    """Projects with filtering and screenshots"""
    serializer_class = ProjectSerializer
    queryset = Project.objects.filter(active=True).order_by('-featured', 'order')
    pagination_class = ProjectPagination
    lookup_field = 'slug'
    
    def get_queryset(self):
        """Filter by category if provided"""
        queryset = super().get_queryset()
        category = self.request.query_params.get('category')
        
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def screenshots(self, request, slug=None):
        """Get screenshots for a specific project"""
        try:
            project = self.get_object()
            screenshots = project.screenshots.all().order_by('order')
            serializer = ProjectScreenshotSerializer(screenshots, many=True)
            return Response(serializer.data)
        except Project.DoesNotExist:
            return Response({'error': 'Project not found'}, status=status.HTTP_404_NOT_FOUND)



class TestimonialViewSet(ReadOnlyViewSet):
    """Read-only testimonials"""
    serializer_class = TestimonialSerializer
    queryset = Testimonial.objects.filter(active=True).order_by('order')



class SocialLinkViewSet(ReadOnlyViewSet):
    """Read-only social links"""
    serializer_class = SocialLinkSerializer
    queryset = SocialLink.objects.filter(active=True).order_by('order')



class ContactSubmissionViewSet(viewsets.ModelViewSet):
    """Contact form submissions"""
    serializer_class = ContactSubmissionSerializer
    queryset = ContactSubmission.objects.all()
    http_method_names = ['post', 'options']  # Only allow POST
    
    def create(self, request, *args, **kwargs):
        """Create a new contact submission"""
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response(
            {'success': True, 'message': 'Message sent successfully'},
            status=status.HTTP_201_CREATED
        )
