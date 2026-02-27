from django.contrib import admin
from .models import (
    Service, Project, ProjectScreenshot,
    Testimonial, SocialLink, ContactSubmission
)



@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    """Admin for services"""
    
    list_display = ('title_en', 'icon_name', 'order', 'active')
    list_filter = ('active', 'order')
    search_fields = ('title_en', 'title_ru', 'title_uz')
    ordering = ('order',)
    
    fieldsets = (
        ('Service Title', {
            'fields': ('title_en', 'title_ru', 'title_uz')
        }),
        ('Service Description', {
            'fields': ('description_en', 'description_ru', 'description_uz')
        }),
        ('Styling', {
            'fields': ('icon_name', 'accent_class', 'border_class'),
            'description': 'Icon name and Tailwind CSS classes for styling'
        }),
        ('Display Settings', {
            'fields': ('order', 'active')
        }),
    )


class ProjectScreenshotInline(admin.TabularInline):
    """Inline screenshots for projects"""
    model = ProjectScreenshot
    extra = 1
    ordering = ('order',)


@admin.register(ProjectScreenshot)
class ProjectScreenshotAdmin(admin.ModelAdmin):
    """Admin for project screenshots"""
    list_display = ('image', 'order')
    ordering = ('order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    """Admin for portfolio projects"""
    
    list_display = ('title_en', 'category', 'featured', 'active', 'order')
    list_filter = ('category', 'featured', 'active', 'created_at')
    search_fields = ('title_en', 'title_ru', 'title_uz', 'slug')
    ordering = ('-featured', 'order')
    prepopulated_fields = {'slug': ('title_en',)}
    inlines = [ProjectScreenshotInline]
    
    fieldsets = (
        ('Project Information', {
            'fields': ('slug', 'title_en', 'title_ru', 'title_uz')
        }),
        ('Category & Technologies', {
            'fields': ('category', 'technologies')
        }),
        ('Description', {
            'fields': ('description_en', 'description_ru', 'description_uz')
        }),
        ('Images', {
            'fields': ('cover_image',)
        }),
        ('Links & Status', {
            'fields': ('live_url', 'featured', 'active', 'order')
        }),
    )



@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    """Admin for testimonials"""
    
    list_display = ('name_en', 'role_en', 'rating', 'order', 'active')
    list_filter = ('active', 'rating', 'order')
    search_fields = ('name_en', 'name_ru', 'name_uz')
    ordering = ('order',)
    
    fieldsets = (
        ('Client Information', {
            'fields': ('name_en', 'name_ru', 'name_uz', 'role_en', 'role_ru', 'role_uz')
        }),
        ('Testimonial Content', {
            'fields': ('content_en', 'content_ru', 'content_uz')
        }),
        ('Rating & Display', {
            'fields': ('rating', 'order', 'active')
        }),
    )



@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    """Admin for social media links"""
    
    list_display = ('label', 'icon_name', 'order', 'active')
    list_filter = ('active', 'order')
    search_fields = ('label',)
    ordering = ('order',)
    
    fieldsets = (
        ('Social Link', {
            'fields': ('label', 'url', 'icon_name')
        }),
        ('Display Settings', {
            'fields': ('order', 'active')
        }),
    )



@admin.register(ContactSubmission)
class ContactSubmissionAdmin(admin.ModelAdmin):
    """Admin for contact form submissions"""
    
    list_display = ('name', 'phone', 'language', 'status', 'created_at')
    list_filter = ('status', 'language', 'created_at')
    search_fields = ('name', 'phone', 'message')
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Submission Information', {
            'fields': ('name', 'phone', 'language', 'created_at', 'updated_at')
        }),
        ('Message', {
            'fields': ('message',)
        }),
        ('Status & Notes', {
            'fields': ('status', 'notes')
        }),
    )
    
    def has_add_permission(self, request):
        """Prevent manual creation of submissions"""
        return False
