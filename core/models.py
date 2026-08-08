from django.db import models
from django.utils.text import slugify


class Production(models.Model):
    STATUS_CHOICES = [('upcoming', 'Upcoming'), ('past', 'Past')]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField(blank=True)
    concept = models.TextField(blank=True, help_text="Artist statement / concept note")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='upcoming')
    date = models.DateField(null=True, blank=True)
    venue = models.CharField(max_length=300, blank=True)
    duration = models.CharField(max_length=100, blank=True, help_text="e.g. 75 minutes")
    ticket_url = models.URLField(blank=True)
    cover_image = models.ImageField(upload_to='productions/covers/', blank=True, null=True)
    poster_image = models.ImageField(upload_to='productions/posters/', blank=True, null=True)

    class Meta:
        ordering = ['-date']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class CastMember(models.Model):
    production = models.ForeignKey(Production, on_delete=models.CASCADE, related_name='cast')
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=200)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='cast/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class ProductionPhoto(models.Model):
    production = models.ForeignKey(Production, on_delete=models.CASCADE, related_name='photos')
    image = models.ImageField(upload_to='productions/photos/')
    caption = models.CharField(max_length=300, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Photo {self.id} — {self.production.title}"


class ProductionVideo(models.Model):
    production = models.ForeignKey(Production, on_delete=models.CASCADE, related_name='videos')
    title = models.CharField(max_length=200)
    embed_url = models.URLField(help_text="YouTube or Vimeo embed URL")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class HomePage(models.Model):
    logo = models.ImageField(upload_to='site/', blank=True, null=True, help_text='Nav logo image. Leave blank to use text.')
    hero_eyebrow = models.CharField(max_length=200, default='An Audio-Visual Experiment')
    hero_tagline = models.CharField(max_length=300, blank=True, default='An experimental audio-visual space where sound, light,\nimage, and performance come together in ways that can’t be repeated.')
    dark_band_heading = models.CharField(max_length=200, default='Made to exist once')
    dark_band_body = models.TextField(blank=True, default='Live Feedback is an experimental audio-visual space where sound, image, light, and performance are allowed to collide. Created by lighting designer and artist Amir Parsa, each edition unfolds live, in a different place, at a different time — and is never staged the same way twice.\n\nInterested in hosting an edition? If you’re a venue, presenter, or curious collaborator — we’d like to hear from you.')

    class Meta:
        verbose_name = 'Home Page'
        verbose_name_plural = 'Home Page'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return 'Home Page'


class AboutPage(models.Model):
    # Header
    header_quote = models.CharField(max_length=300, default='"Sound becomes image. Light becomes part of the performance."')
    header_intro = models.TextField(blank=True, default='Live Feedback is an experimental audio-visual space created by lighting designer and artist Amir Parsa, where sound, image, light, and performance are allowed to collide.')

    # Stats
    stat1_num   = models.CharField(max_length=20, default='1×')
    stat1_label = models.CharField(max_length=100, default='Performed, Never Repeated')
    stat2_num   = models.CharField(max_length=20, default='∞')
    stat2_label = models.CharField(max_length=100, default='Combinations of Light & Sound')
    stat3_num   = models.CharField(max_length=20, default='0')
    stat3_label = models.CharField(max_length=100, default='Two Nights Alike')

    # Story
    story_body = models.TextField(blank=True, default='Live Feedback is an experimental audio-visual space where sound, image, light, and performance are allowed to collide. An experimental audio-visual space where sound, light, image, and performance come together in ways that can’t be repeated.\n\nCreated by lighting designer and artist Amir Parsa, each edition of Feedback unfolds as a live, unrepeatable performance — sound becomes image, light becomes part of the performance itself, momentary and impossible to stage the same way twice.\n\nFeedback isn’t a fixed production. It’s a recurring experiment, held in different spaces, at different times, always made to exist once.')

    # Values
    value1_label = models.CharField(max_length=100, default='One Night Only')
    value1_text  = models.TextField(blank=True, default='Every edition of Feedback is made to exist once. Nothing is restaged, nothing is repeated — what happens in the room only happens that night.')
    value2_label = models.CharField(max_length=100, default='Sound & Light as One')
    value2_text  = models.TextField(blank=True, default='Sound becomes image. Light becomes part of the performance. Feedback treats sound and light as a single instrument, played live.')
    value3_label = models.CharField(max_length=100, default='Live Collision')
    value3_text  = models.TextField(blank=True, default='Sound, image, light, and performance are allowed to collide in real time — an experiment, not a fixed script.')

    # CTA
    cta_heading = models.CharField(max_length=200, default='Interested in hosting an edition of Feedback?')

    class Meta:
        verbose_name = 'About Page'
        verbose_name_plural = 'About Page'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return 'About Page'


class HomePhoto(models.Model):
    home_page = models.ForeignKey('HomePage', on_delete=models.CASCADE, related_name='photos', default=1)
    image = models.ImageField(upload_to='home/strip/')
    caption = models.CharField(max_length=200, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.caption or f'Photo {self.order + 1}'


class Founder(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=200)
    bio = models.TextField()
    photo = models.ImageField(upload_to='founders/', blank=True, null=True)
    website = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.name


class ContactPage(models.Model):
    intro_text = models.TextField(blank=True, default="Live Feedback appears in different spaces and different times. If you're a venue, presenter, or curious collaborator, get in touch.")
    booking_desc = models.TextField(blank=True, default="Venues, presenters, and spaces interested in hosting an edition of Feedback.")
    press_desc = models.TextField(blank=True, default="Media inquiries, interviews, and press accreditation.")
    general_desc = models.TextField(blank=True, default="Questions, collaborations, and anything else.")
    location = models.CharField(max_length=200, blank=True, default="")

    class Meta:
        verbose_name = 'Contact Page'
        verbose_name_plural = 'Contact Page'

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return 'Contact Page'


SUBJECT_CHOICES = [
    ('general', 'General'),
    ('booking', 'Booking'),
    ('press', 'Press'),
]


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=10, choices=SUBJECT_CHOICES, default='general')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.get_subject_display()}) — {self.created_at.strftime('%Y-%m-%d')}"
