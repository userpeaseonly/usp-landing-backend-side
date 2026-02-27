from rest_framework import serializers
from .models import (
    Service, Project, ProjectScreenshot,
    Testimonial, SocialLink, ContactSubmission
)


class ProjectScreenshotSerializer(serializers.ModelSerializer):
    """Serializer for project screenshots"""
    class Meta:
        model = ProjectScreenshot
        fields = ['id', 'image', 'order']


class ProjectSerializer(serializers.ModelSerializer):
    """Serializer for projects with screenshots"""
    screenshots = ProjectScreenshotSerializer(many=True, read_only=True)
    
    class Meta:
        model = Project
        fields = [
            'id', 'slug', 'title_en', 'title_ru', 'title_uz',
            'description_en', 'description_ru', 'description_uz',
            'category', 'cover_image', 'technologies', 'featured',
            'active', 'live_url', 'order', 'screenshots', 'created_at', 'updated_at'
        ]


class ServiceSerializer(serializers.ModelSerializer):
    """Serializer for services"""
    class Meta:
        model = Service
        fields = [
            'id', 'title_en', 'title_ru', 'title_uz',
            'description_en', 'description_ru', 'description_uz',
            'icon_name', 'accent_class', 'border_class',
            'order', 'active'
        ]



class TestimonialSerializer(serializers.ModelSerializer):
    """Serializer for testimonials"""
    class Meta:
        model = Testimonial
        fields = [
            'id', 'name_en', 'name_ru', 'name_uz',
            'role_en', 'role_ru', 'role_uz',
            'content_en', 'content_ru', 'content_uz',
            'rating', 'order', 'active'
        ]





class SocialLinkSerializer(serializers.ModelSerializer):
    """Serializer for social links"""
    class Meta:
        model = SocialLink
        fields = ['id', 'label', 'url', 'icon_name', 'order', 'active']



class ContactSubmissionSerializer(serializers.ModelSerializer):
    """Serializer for contact form submissions"""
    class Meta:
        model = ContactSubmission
        fields = ['id', 'name', 'phone', 'message', 'language', 'created_at']
        read_only_fields = ['id', 'created_at']
