from django.core.management.base import BaseCommand
from cms.models import (
    SiteSettings, NavItem, HeroSection, HeroStat, Service, Project,
    Testimonial, WhySection, WhyStat, WhyFeature, CTASection, TrustIndicator,
    SocialLink, FloatingCallButton
)


class Command(BaseCommand):
    help = 'Seed database with initial content from frontend'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting to seed database...'))

        # Create Site Settings
        settings, created = SiteSettings.objects.get_or_create(
            pk=1,
            defaults={
                'company_name': 'United Software Platforms',
                'phone': '+998 94 507 40 11',
                'email': 'info@usp.uz',
                'address': 'Tashkent, Uzbekistan',
                'footer_description_en': 'United Software Platforms builds custom digital solutions that accelerate businesses. From CRMs to mobile apps, we transform ideas into powerful software.',
                'footer_description_ru': 'United Software Platforms создаёт индивидуальные цифровые решения для ускорения бизнеса. От CRM до мобильных приложений.',
                'footer_description_uz': 'United Software Platforms biznesni tezlashtiruvchi maxsus raqamli yechimlarni yaratadi. CRM dan mobil ilovalargacha.',
                'footer_rights_text': 'All rights reserved.',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created Site Settings'))
        else:
            self.stdout.write(self.style.WARNING('! Site Settings already exists'))

        # Create Navigation Items
        nav_items = [
            {
                'label_en': 'Services',
                'label_ru': 'Услуги',
                'label_uz': 'Xizmatlar',
                'href': '#services',
                'order': 1,
            },
            {
                'label_en': 'Projects',
                'label_ru': 'Проекты',
                'label_uz': 'Loyihalar',
                'href': '#projects',
                'order': 2,
            },
            {
                'label_en': 'Why USP',
                'label_ru': 'Почему USP',
                'label_uz': 'Nima uchun USP',
                'href': '#why',
                'order': 3,
            },
            {
                'label_en': 'Testimonials',
                'label_ru': 'Отзывы',
                'label_uz': 'Fikrlar',
                'href': '#testimonials',
                'order': 4,
            },
            {
                'label_en': 'Contact',
                'label_ru': 'Контакты',
                'label_uz': 'Aloqa',
                'href': '#contact',
                'order': 5,
            },
        ]

        for nav_data in nav_items:
            _, created = NavItem.objects.get_or_create(
                href=nav_data['href'],
                defaults=nav_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created NavItem: {nav_data["label_en"]}'))

        # Create Hero Stats
        hero_stats = [
            {
                'value_en': '50+',
                'value_ru': '50+',
                'value_uz': '50+',
                'label_en': 'Projects Delivered',
                'label_ru': 'Проектов выполнено',
                'label_uz': 'Tugallangan loyihalar',
                'order': 1,
            },
            {
                'value_en': '98%',
                'value_ru': '98%',
                'value_uz': '98%',
                'label_en': 'Client Satisfaction',
                'label_ru': 'Довольных клиентов',
                'label_uz': 'Mijozlar mamnuniyati',
                'order': 2,
            },
            {
                'value_en': '5+',
                'value_ru': '5+',
                'value_uz': '5+',
                'label_en': 'Years Experience',
                'label_ru': 'Лет опыта',
                'label_uz': 'Yillik tajriba',
                'order': 3,
            },
        ]

        hero_stat_objs = []
        for stat_data in hero_stats:
            stat, created = HeroStat.objects.get_or_create(
                value_en=stat_data['value_en'],
                defaults=stat_data
            )
            hero_stat_objs.append(stat)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created HeroStat: {stat_data["label_en"]}'))

        # Create Hero Section
        hero, created = HeroSection.objects.get_or_create(
            pk=1,
            defaults={
                'badge_en': 'United Software Platforms',
                'badge_ru': 'United Software Platforms',
                'badge_uz': 'United Software Platforms',
                'title1_en': 'Custom Software',
                'title1_ru': 'Индивидуальное ПО',
                'title1_uz': 'Maxsus Dasturiy Ta\'minot',
                'title2_en': 'That Accelerates',
                'title2_ru': 'Которое Ускоряет',
                'title2_uz': 'Biznesingizni',
                'title3_en': 'Your Business',
                'title3_ru': 'Ваш Бизнес',
                'title3_uz': 'Tezlashtiradi',
                'subtitle_en': 'USP builds powerful web apps, CRMs, and business automation tools tailored to your workflow. From concept to deployment, we transform ideas into reality.',
                'subtitle_ru': 'USP создаёт мощные веб-приложения, CRM и инструменты автоматизации бизнеса, адаптированные под ваши процессы.',
                'subtitle_uz': 'USP kuchli veb-ilovalar, CRM va biznes avtomatlashtirish vositalarini yaratadi.',
                'cta1_text_en': 'Start a Project',
                'cta1_text_ru': 'Начать проект',
                'cta1_text_uz': 'Loyiha boshlash',
                'cta2_text_en': 'See Our Work',
                'cta2_text_ru': 'Наши работы',
                'cta2_text_uz': 'Ishlarimizni ko\'rish',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created HeroSection'))
            hero.stats.set(hero_stat_objs)

        # Create Services
        services = [
            {
                'title_en': 'Custom CRM Systems',
                'title_ru': 'CRM системы',
                'title_uz': 'CRM tizimlari',
                'description_en': 'Tailored customer relationship management solutions that streamline your sales pipeline and boost conversions.',
                'description_ru': 'Индивидуальные решения для управления клиентами, оптимизирующие продажи и повышающие конверсию.',
                'description_uz': 'Savdo jarayonlarini optimallashtiruvchi va konversiyani oshiruvchi mijozlarni boshqarish yechimlari.',
                'icon_name': 'BarChart3',
                'accent_class': 'bg-purple-500/10',
                'border_class': 'border-purple-500/20',
                'order': 1,
            },
            {
                'title_en': 'Business Automation',
                'title_ru': 'Автоматизация бизнеса',
                'title_uz': 'Biznes avtomatlashtirish',
                'description_en': 'Intelligent automation tools that eliminate repetitive tasks and optimize your business workflows.',
                'description_ru': 'Интеллектуальные инструменты автоматизации, устраняющие рутинные задачи и оптимизирующие процессы.',
                'description_uz': 'Takroriy vazifalarni yo\'q qiluvchi va ish jarayonlarini optimallashtiruvchi aqlli vositalar.',
                'icon_name': 'Zap',
                'accent_class': 'bg-yellow-500/10',
                'border_class': 'border-yellow-500/20',
                'order': 2,
            },
            {
                'title_en': 'Mobile Applications',
                'title_ru': 'Мобильные приложения',
                'title_uz': 'Mobil ilovalar',
                'description_en': 'Native and cross-platform mobile apps with stunning UI and seamless user experiences.',
                'description_ru': 'Нативные и кроссплатформенные мобильные приложения с потрясающим дизайном.',
                'description_uz': 'Ajoyib dizayn va foydalanuvchi tajribasiga ega mahalliy va kross-platformali mobil ilovalar.',
                'icon_name': 'Smartphone',
                'accent_class': 'bg-pink-500/10',
                'border_class': 'border-pink-500/20',
                'order': 3,
            },
            {
                'title_en': 'Web Applications',
                'title_ru': 'Веб-приложения',
                'title_uz': 'Veb-ilovalar',
                'description_en': 'Scalable, secure web applications built with cutting-edge technologies and best practices.',
                'description_ru': 'Масштабируемые, безопасные веб-приложения на современных технологиях.',
                'description_uz': 'Zamonaviy texnologiyalar bilan qurilgan kengaytiriladigan, xavfsiz veb-ilovalar.',
                'icon_name': 'Globe',
                'accent_class': 'bg-blue-500/10',
                'border_class': 'border-blue-500/20',
                'order': 4,
            },
        ]

        for service_data in services:
            _, created = Service.objects.get_or_create(
                title_en=service_data['title_en'],
                defaults=service_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created Service: {service_data["title_en"]}'))

        # Create Sample Testimonials
        testimonials = [
            {
                'name_en': 'Dilshod Rahimov',
                'name_ru': 'Дилшод Рахимов',
                'name_uz': 'Dilshod Rahimov',
                'role_en': 'CEO, TechFlow Inc.',
                'role_ru': 'Генеральный директор, TechFlow Inc.',
                'role_uz': 'Bosh direktor, TechFlow Inc.',
                'content_en': 'USP transformed our entire business operations. The custom CRM they built increased our sales team\'s efficiency by 300%. Exceptional work!',
                'content_ru': 'USP трансформировали всю нашу бизнес-операцию. Разработанная ими CRM увеличила эффективность нашего отдела продаж на 300%. Исключительная работа!',
                'content_uz': 'USP bizning butun biznes jarayonlarimizni o\'zgartirdi. Ular yaratgan CRM tizimi savdo jamoamizning samaradorligini 300% oshirdi. Ajoyib ish!',
                'rating': 5,
                'order': 1,
            },
            {
                'name_en': 'Aziza Karimova',
                'name_ru': 'Азиза Каримова',
                'name_uz': 'Aziza Karimova',
                'role_en': 'Founder, LogiPro',
                'role_ru': 'Основатель, LogiPro',
                'role_uz': 'Asoschisi, LogiPro',
                'content_en': 'The mobile app USP developed for us exceeded all expectations. User adoption was immediate, and we saw ROI within the first month.',
                'content_ru': 'Мобильное приложение, разработанное USP, превзошло все ожидания. Пользователи приняли его мгновенно, и мы увидели ROI в первый же месяц.',
                'content_uz': 'USP tomonidan ishlab chiqilgan mobil ilova barcha kutganlarimizdan oshib ketdi. Foydalanuvchilar uni darhol qabul qilishdi va biz birinchi oyda ROI oldik.',
                'rating': 5,
                'order': 2,
            },
        ]

        for testimonial_data in testimonials:
            _, created = Testimonial.objects.get_or_create(
                name_en=testimonial_data['name_en'],
                defaults=testimonial_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created Testimonial: {testimonial_data["name_en"]}'))

        # Create Floating Call Button
        _, created = FloatingCallButton.objects.get_or_create(
            pk=1,
            defaults={
                'label_en': 'Call us',
                'label_ru': 'Позвоните нам',
                'label_uz': 'Bizga qo\'ng\'iroq qiling',
                'title_en': 'Click to call +998 94 507 40 11',
                'title_ru': 'Нажмите, чтобы позвонить +998 94 507 40 11',
                'title_uz': '+998 94 507 40 11 raqamiga qo\'ng\'iroq qilish',
                'phone_number': '+998 94 507 40 11',
                'enabled': True,
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created FloatingCallButton'))

        # Create Why USP Stats
        why_stats = [
            {
                'value_en': '24/7',
                'value_ru': '24/7',
                'value_uz': '24/7',
                'label_en': 'Support Available',
                'label_ru': 'Поддержка',
                'label_uz': 'Qo\'llab-quvvatlash',
                'order': 1,
            },
            {
                'value_en': '100%',
                'value_ru': '100%',
                'value_uz': '100%',
                'label_en': 'Project Success Rate',
                'label_ru': 'Успешных проектов',
                'label_uz': 'Muvaffaqiyatli loyihalar',
                'order': 2,
            },
        ]

        why_stat_objs = []
        for stat_data in why_stats:
            stat, created = WhyStat.objects.get_or_create(
                value_en=stat_data['value_en'],
                defaults=stat_data
            )
            why_stat_objs.append(stat)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created WhyStat: {stat_data["label_en"]}'))

        # Create Why USP Features
        why_features = [
            {
                'icon_name': 'Zap',
                'title_en': 'Lightning Fast Delivery',
                'title_ru': 'Быстрая разработка',
                'title_uz': 'Tezkor yetkazib berish',
                'description_en': 'Our agile methodology ensures rapid development cycles without compromising quality.',
                'description_ru': 'Agile методология обеспечивает быстрые циклы разработки без потери качества.',
                'description_uz': 'Agile metodologiyamiz sifatni yo\'qotmasdan tezkor ishlab chiqish davrlarini ta\'minlaydi.',
                'color_class': 'text-yellow-600',
                'order': 1,
            },
            {
                'icon_name': 'Layers',
                'title_en': 'Scalable Architecture',
                'title_ru': 'Масштабируемая архитектура',
                'title_uz': 'Kengaytiriladigan arxitektura',
                'description_en': 'Built for growth. Our solutions use modern, scalable architecture.',
                'description_ru': 'Создано для роста. Наши решения используют современную архитектуру.',
                'description_uz': 'O\'sish uchun qurilgan. Bizning yechimlarimiz zamonaviy arxitekturani ishlatadi.',
                'color_class': 'text-blue-600',
                'order': 2,
            },
        ]

        why_feature_objs = []
        for feature_data in why_features:
            feature, created = WhyFeature.objects.get_or_create(
                title_en=feature_data['title_en'],
                defaults=feature_data
            )
            why_feature_objs.append(feature)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created WhyFeature: {feature_data["title_en"]}'))

        # Create Why Section
        why, created = WhySection.objects.get_or_create(
            pk=1,
            defaults={
                'tag_en': 'Why Choose Us',
                'tag_ru': 'Почему мы',
                'tag_uz': 'Nima uchun biz',
                'title1_en': 'Your Success Is',
                'title1_ru': 'Ваш успех —',
                'title1_uz': 'Sizning muvaffaqiyatingiz —',
                'title2_en': 'Our Mission',
                'title2_ru': 'Наша миссия',
                'title2_uz': 'Bizning missionimiz',
                'subtitle_en': 'We don\'t just build software—we craft digital experiences that transform businesses.',
                'subtitle_ru': 'Мы не просто создаём ПО — мы создаём цифровой опыт.',
                'subtitle_uz': 'Biz shunchaki dasturiy ta\'minot yaratmaymiz — biz biznesni o\'zgartiradigan raqamli tajribalarni yaratamiz.',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created WhySection'))
            why.stats.set(why_stat_objs)
            why.features.set(why_feature_objs)

        # Create Trust Indicators
        trust_indicators = [
            {
                'text_en': 'Free consultation',
                'text_ru': 'Бесплатная консультация',
                'text_uz': 'Bepul konsultatsiya',
                'order': 1,
            },
            {
                'text_en': 'No commitment required',
                'text_ru': 'Без обязательств',
                'text_uz': 'Majburiyatsiz',
                'order': 2,
            },
            {
                'text_en': 'Response within 24 hours',
                'text_ru': 'Ответ в течение 24 часов',
                'text_uz': '24 soat ichida javob',
                'order': 3,
            },
        ]

        trust_objs = []
        for trust_data in trust_indicators:
            trust, created = TrustIndicator.objects.get_or_create(
                text_en=trust_data['text_en'],
                defaults=trust_data
            )
            trust_objs.append(trust)
            if created:
                self.stdout.write(self.style.SUCCESS(f'✓ Created TrustIndicator: {trust_data["text_en"]}'))

        # Create CTA Section
        cta, created = CTASection.objects.get_or_create(
            pk=1,
            defaults={
                'badge_en': 'Ready to transform your business?',
                'badge_ru': 'Готовы трансформировать бизнес?',
                'badge_uz': 'Biznesingizni o\'zgartirishga tayyormisiz?',
                'title1_en': 'Let\'s Build',
                'title1_ru': 'Давайте создадим',
                'title1_uz': 'Keling birgalikda',
                'title2_en': 'Something',
                'title2_ru': 'Что-то',
                'title2_uz': 'Ajoyib narsa',
                'title3_en': 'Amazing Together',
                'title3_ru': 'Потрясающее вместе',
                'title3_uz': 'Yarataylik',
                'subtitle_en': 'Whether you have a detailed spec or just an idea, we\'re here to help.',
                'subtitle_ru': 'Есть детальное ТЗ или просто идея — мы поможем воплотить вашу мечту.',
                'subtitle_uz': 'Batafsil TZ yoki shunchaki g\'oya bo\'lsa ham — biz maqsadingizni amalga oshirishga yordam beramiz.',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('✓ Created CTASection'))
            cta.trust_indicators.set(trust_objs)

        self.stdout.write(self.style.SUCCESS('\n✓ Database seeding completed successfully!'))
        self.stdout.write(self.style.WARNING('\nNext steps:'))
        self.stdout.write('1. Log in to admin at http://localhost:8000/admin/')
        self.stdout.write('2. Add projects to the Portfolio')
        self.stdout.write('3. Upload project cover images and screenshots')
        self.stdout.write('4. Customize content as needed')
