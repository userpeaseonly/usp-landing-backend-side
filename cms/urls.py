from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .viewsets import (
    ServiceViewSet, ProjectViewSet, TestimonialViewSet,
    SocialLinkViewSet, ContactSubmissionViewSet
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'services', ServiceViewSet, basename='service')
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'testimonials', TestimonialViewSet, basename='testimonial')
router.register(r'social', SocialLinkViewSet, basename='social')
router.register(r'contact', ContactSubmissionViewSet, basename='contact')

urlpatterns = [
    path('api/', include(router.urls)),
]
