from django.contrib import admin
from django.utils.html import format_html
from .models import Production, CastMember, ProductionPhoto, ProductionVideo, ContactMessage, Founder, HomePage, HomePhoto, AboutPage, ContactPage, Artist


class CastMemberInline(admin.TabularInline):
    model = CastMember
    extra = 1
    fields = ['order', 'name', 'role']


class ProductionPhotoInline(admin.TabularInline):
    model = ProductionPhoto
    extra = 1
    fields = ['order', 'image', 'image_preview', 'caption', 'credit']
    readonly_fields = ['image_preview']

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:70px;object-fit:cover;">', obj.image.url)
        return '—'
    image_preview.short_description = 'Preview'


class ProductionVideoInline(admin.TabularInline):
    model = ProductionVideo
    extra = 1
    fields = ['order', 'title', 'embed_url']


@admin.register(Production)
class ProductionAdmin(admin.ModelAdmin):
    list_display = ['title', 'status', 'date', 'venue', 'cover_preview']
    list_filter = ['status']
    search_fields = ['title', 'venue']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [CastMemberInline, ProductionVideoInline, ProductionPhotoInline]
    fieldsets = [
        (None, {'fields': ['title', 'slug', 'status']}),
        ('Details', {'fields': ['date', 'venue', 'duration', 'ticket_url']}),
        ('Content', {'fields': ['description', 'concept']}),
        ('Images', {'fields': ['cover_image', 'poster_image']}),
    ]

    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="height:45px;object-fit:cover;">', obj.cover_image.url)
        return '—'
    cover_preview.short_description = 'Cover'


@admin.register(Founder)
class FounderAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'order', 'photo_preview']
    list_editable = ['order']
    fields = ['order', 'name', 'role', 'bio', 'photo', 'photo_preview', 'website']
    readonly_fields = ['photo_preview']

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="height:80px;width:80px;object-fit:cover;border-radius:4px;">',
                obj.photo.url
            )
        return '—'
    photo_preview.short_description = 'Preview'


class HomePhotoInline(admin.TabularInline):
    model = HomePhoto
    extra = 1
    fields = ['order', 'image', 'photo_preview', 'caption']
    readonly_fields = ['photo_preview']

    def photo_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:70px;object-fit:cover;border-radius:2px;">', obj.image.url)
        return '—'
    photo_preview.short_description = 'Preview'


@admin.register(HomePage)
class HomePageAdmin(admin.ModelAdmin):
    inlines = [HomePhotoInline]
    fieldsets = [
        ('Branding', {'fields': ['logo']}),
        ('Hero', {'fields': ['hero_eyebrow', 'hero_tagline', 'hero_kicker']}),
        ('What Makes It Different', {'fields': [
            'diff_heading',
            ('stmt1_heading', 'stmt1_text'),
            ('stmt2_heading', 'stmt2_text'),
            ('stmt3_heading', 'stmt3_text'),
        ]}),
        ('The Live Feedback Idea', {'fields': ['idea_heading', 'idea_body', 'idea_button_text', 'idea_button_url']}),
        ('Dark Band', {'fields': ['dark_band_heading', 'dark_band_body']}),
    ]

    def has_add_permission(self, request):
        return not HomePage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    fieldsets = [
        ('Header', {'fields': ['header_quote', 'header_intro']}),
        ('Stats', {'fields': [
            ('stat1_num', 'stat1_label'),
            ('stat2_num', 'stat2_label'),
            ('stat3_num', 'stat3_label'),
        ]}),
        ('The Practice', {'fields': ['story_body']}),
        ('The Collision — Value 1', {'fields': ['value1_label', 'value1_text']}),
        ('The Collision — Value 2', {'fields': ['value2_label', 'value2_text']}),
        ('The Collision — Value 3', {'fields': ['value3_label', 'value3_text']}),
        ('CTA', {'fields': ['cta_heading']}),
    ]

    def has_add_permission(self, request):
        return not AboutPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(ContactPage)
class ContactPageAdmin(admin.ModelAdmin):
    fieldsets = [
        ('Introduction', {'fields': ['intro_text']}),
        ('Contact Types', {'fields': ['booking_desc', 'press_desc', 'general_desc']}),
        ('Location', {'fields': ['location']}),
        ('Links', {'fields': ['contact_email', 'youtube_url']}),
    ]

    def has_add_permission(self, request):
        return not ContactPage.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(Artist)
class ArtistAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'order', 'photo_preview']
    list_editable = ['order']
    fields = ['order', 'name', 'role', 'bio', 'photo', 'photo_preview', 'photo_credit', 'instagram']
    readonly_fields = ['photo_preview']

    def photo_preview(self, obj):
        if obj.photo:
            return format_html(
                '<img src="{}" style="height:80px;width:80px;object-fit:cover;border-radius:4px;">',
                obj.photo.url
            )
        return '—'
    photo_preview.short_description = 'Preview'


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']
    list_filter = ['subject']
    readonly_fields = ['name', 'email', 'subject', 'message', 'created_at']

    def has_add_permission(self, request):
        return False
