from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class SiteSettings(models.Model):
    """Global site settings (singleton pattern)"""
    
    company_name = models.CharField(max_length=255, default="United Software Platforms")
    phone = models.CharField(max_length=20, default="+998 94 507 40 11", help_text="Main phone number")
    email = models.EmailField(default="info@usp.uz")
    address = models.TextField(default="", blank=True)
    logo = models.ImageField(upload_to="logo/", blank=True, null=True, help_text="Company logo")
    
    footer_description_en = models.TextField(blank=True)
    footer_description_ru = models.TextField(blank=True)
    footer_description_uz = models.TextField(blank=True)
    
    footer_rights_text = models.CharField(max_length=255, default="All rights reserved.", help_text="Copyright text for footer")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"
    
    def __str__(self):
        return "Site Settings"
    
    def save(self, *args, **kwargs):
        """Ensure only one instance exists"""
        if not self.pk and SiteSettings.objects.exists():
            self.pk = SiteSettings.objects.first().pk
        super().save(*args, **kwargs)


class NavItem(models.Model):
    """Navigation bar items"""
    
    label_en = models.CharField(max_length=100)
    label_ru = models.CharField(max_length=100)
    label_uz = models.CharField(max_length=100)
    
    href = models.CharField(max_length=255, help_text="URL or anchor (e.g., #services)")
    order = models.PositiveIntegerField(default=0)
    visible = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Navigation Item"
        verbose_name_plural = "Navigation Items"
    
    def __str__(self):
        return self.label_en


class HeroStat(models.Model):
    """Statistics for Hero section"""
    
    value_en = models.CharField(max_length=100)
    value_ru = models.CharField(max_length=100)
    value_uz = models.CharField(max_length=100)
    
    label_en = models.CharField(max_length=200)
    label_ru = models.CharField(max_length=200)
    label_uz = models.CharField(max_length=200)
    
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Hero Statistic"
    
    def __str__(self):
        return self.value_en


class HeroSection(models.Model):
    """Hero section content"""
    
    badge_en = models.CharField(max_length=200)
    badge_ru = models.CharField(max_length=200)
    badge_uz = models.CharField(max_length=200)
    
    title1_en = models.CharField(max_length=200, help_text="First part of title")
    title1_ru = models.CharField(max_length=200)
    title1_uz = models.CharField(max_length=200)
    
    title2_en = models.CharField(max_length=200, help_text="Second part of title")
    title2_ru = models.CharField(max_length=200)
    title2_uz = models.CharField(max_length=200)
    
    title3_en = models.CharField(max_length=200, help_text="Third part of title")
    title3_ru = models.CharField(max_length=200)
    title3_uz = models.CharField(max_length=200)
    
    subtitle_en = models.TextField()
    subtitle_ru = models.TextField()
    subtitle_uz = models.TextField()
    
    cta1_text_en = models.CharField(max_length=100, help_text="First CTA button text")
    cta1_text_ru = models.CharField(max_length=100)
    cta1_text_uz = models.CharField(max_length=100)
    
    cta2_text_en = models.CharField(max_length=100, help_text="Second CTA button text")
    cta2_text_ru = models.CharField(max_length=100)
    cta2_text_uz = models.CharField(max_length=100)
    
    stats = models.ManyToManyField(HeroStat, blank=True, related_name="hero_sections")
    
    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"
    
    def __str__(self):
        return "Hero Section"


class Service(models.Model):
    """Service offerings"""
    
    title_en = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200)
    title_uz = models.CharField(max_length=200)
    
    description_en = models.TextField()
    description_ru = models.TextField()
    description_uz = models.TextField()
    
    icon_name = models.CharField(
        max_length=100,
        help_text="Icon name (e.g., 'Database', 'Cog', 'Smartphone')"
    )
    
    accent_class = models.CharField(
        max_length=100,
        default="bg-blue-500/10",
        help_text="Tailwind background color class"
    )
    
    border_class = models.CharField(
        max_length=100,
        default="border-blue-500/20",
        help_text="Tailwind border color class"
    )
    
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Service"
    
    def __str__(self):
        return self.title_en


class Project(models.Model):
    """Portfolio projects"""
    
    CATEGORY_CHOICES = [
        ('website', 'Website'),
        ('crm', 'CRM'),
        ('lms', 'LMS'),
        ('mobile', 'Mobile App'),
    ]
    
    slug = models.SlugField(unique=True, help_text="URL-friendly identifier")
    
    title_en = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200)
    title_uz = models.CharField(max_length=200)
    
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    
    technologies = models.CharField(
        max_length=500,
        blank=True,
        help_text="Comma-separated list (e.g., React, Django, PostgreSQL)"
    )
    
    description_en = models.TextField()
    description_ru = models.TextField()
    description_uz = models.TextField()
    
    cover_image = models.ImageField(upload_to="projects/covers/")
    
    featured = models.BooleanField(default=False)
    live_url = models.URLField(blank=True, help_text="Link to live website")
    
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-featured', 'order']
        verbose_name = "Project"
    
    def __str__(self):
        return self.title_en


class ProjectScreenshot(models.Model):
    """Screenshots for a project"""
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='screenshots')
    image = models.ImageField(upload_to="projects/screenshots/")
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Project Screenshot"
    
    def __str__(self):
        return f"{self.project.title_en} - Screenshot {self.order}"


class WhyStat(models.Model):
    """Statistics for Why USP section"""
    
    value_en = models.CharField(max_length=100)
    value_ru = models.CharField(max_length=100)
    value_uz = models.CharField(max_length=100)
    
    label_en = models.CharField(max_length=200)
    label_ru = models.CharField(max_length=200)
    label_uz = models.CharField(max_length=200)
    
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Why USP Statistic"
    
    def __str__(self):
        return self.value_en


class WhyFeature(models.Model):
    """Features for Why USP section"""
    
    icon_name = models.CharField(max_length=100, help_text="Icon name (e.g., 'Zap', 'Layers')")
    
    title_en = models.CharField(max_length=200)
    title_ru = models.CharField(max_length=200)
    title_uz = models.CharField(max_length=200)
    
    description_en = models.TextField()
    description_ru = models.TextField()
    description_uz = models.TextField()
    
    color_class = models.CharField(
        max_length=100,
        default="text-blue-600",
        help_text="Tailwind text color class"
    )
    
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Why USP Feature"
    
    def __str__(self):
        return self.title_en


class WhySection(models.Model):
    """Why choose USP section"""
    
    tag_en = models.CharField(max_length=100)
    tag_ru = models.CharField(max_length=100)
    tag_uz = models.CharField(max_length=100)
    
    title1_en = models.CharField(max_length=200)
    title1_ru = models.CharField(max_length=200)
    title1_uz = models.CharField(max_length=200)
    
    title2_en = models.CharField(max_length=200)
    title2_ru = models.CharField(max_length=200)
    title2_uz = models.CharField(max_length=200)
    
    subtitle_en = models.TextField()
    subtitle_ru = models.TextField()
    subtitle_uz = models.TextField()
    
    stats = models.ManyToManyField(WhyStat, blank=True, related_name="why_sections")
    features = models.ManyToManyField(WhyFeature, blank=True, related_name="why_sections")
    
    class Meta:
        verbose_name = "Why USP Section"
        verbose_name_plural = "Why USP Sections"
    
    def __str__(self):
        return "Why USP Section"


class Testimonial(models.Model):
    """Client testimonials"""
    
    name_en = models.CharField(max_length=200)
    name_ru = models.CharField(max_length=200)
    name_uz = models.CharField(max_length=200)
    
    role_en = models.CharField(max_length=200)
    role_ru = models.CharField(max_length=200)
    role_uz = models.CharField(max_length=200)
    
    content_en = models.TextField()
    content_ru = models.TextField()
    content_uz = models.TextField()
    
    rating = models.PositiveIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Rating from 1 to 5 stars"
    )
    
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Testimonial"
    
    def __str__(self):
        return self.name_en


class TrustIndicator(models.Model):
    """Trust indicators for CTA section"""
    
    text_en = models.CharField(max_length=200, help_text="e.g., 'Free consultation'")
    text_ru = models.CharField(max_length=200)
    text_uz = models.CharField(max_length=200)
    
    order = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Trust Indicator"
    
    def __str__(self):
        return self.text_en


class CTASection(models.Model):
    """Call-to-Action section"""
    
    badge_en = models.CharField(max_length=200)
    badge_ru = models.CharField(max_length=200)
    badge_uz = models.CharField(max_length=200)
    
    title1_en = models.CharField(max_length=200)
    title1_ru = models.CharField(max_length=200)
    title1_uz = models.CharField(max_length=200)
    
    title2_en = models.CharField(max_length=200)
    title2_ru = models.CharField(max_length=200)
    title2_uz = models.CharField(max_length=200)
    
    title3_en = models.CharField(max_length=200)
    title3_ru = models.CharField(max_length=200)
    title3_uz = models.CharField(max_length=200)
    
    subtitle_en = models.TextField()
    subtitle_ru = models.TextField()
    subtitle_uz = models.TextField()
    
    trust_indicators = models.ManyToManyField(TrustIndicator, blank=True, related_name="cta_sections")
    
    class Meta:
        verbose_name = "CTA Section"
        verbose_name_plural = "CTA Sections"
    
    def __str__(self):
        return "CTA Section"


class SocialLink(models.Model):
    """Social media links"""
    
    label = models.CharField(max_length=100, help_text="e.g., 'Facebook', 'Twitter'")
    url = models.URLField()
    icon_name = models.CharField(max_length=100, help_text="Icon name (e.g., 'Facebook', 'Linkedin')")
    order = models.PositiveIntegerField(default=0)
    active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Social Link"
    
    def __str__(self):
        return self.label


class FloatingCallButton(models.Model):
    """Floating call button on the page"""
    
    label_en = models.CharField(max_length=100)
    label_ru = models.CharField(max_length=100)
    label_uz = models.CharField(max_length=100)
    
    title_en = models.CharField(max_length=255, help_text="Tooltip text")
    title_ru = models.CharField(max_length=255)
    title_uz = models.CharField(max_length=255)
    
    phone_number = models.CharField(max_length=20, default="+998 94 507 40 11")
    enabled = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Floating Call Button"
        verbose_name_plural = "Floating Call Buttons"
    
    def __str__(self):
        return self.label_en


class ContactSubmission(models.Model):
    """Contact form submissions"""
    
    STATUS_CHOICES = [
        ('new', 'New'),
        ('processing', 'Processing'),
        ('closed', 'Closed'),
    ]
    
    LANGUAGE_CHOICES = [
        ('en', 'English'),
        ('ru', 'Russian'),
        ('uz', 'Uzbek'),
    ]
    
    name = models.CharField(max_length=255)
    phone = models.CharField(max_length=20)
    message = models.TextField()
    language = models.CharField(max_length=10, choices=LANGUAGE_CHOICES, default='en')
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    notes = models.TextField(blank=True, help_text="Internal notes")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Submission"
    
    def __str__(self):
        return f"{self.name} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
