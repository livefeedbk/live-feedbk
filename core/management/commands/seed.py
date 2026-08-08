from django.core.management.base import BaseCommand
from core.models import Founder


FOUNDERS = [
    {
        'name': 'Amir Parsa',
        'role': 'Lighting Designer & Artist',
        'bio': (
            'Amir Parsa is a lighting designer and artist working at the intersection of sound, image, '
            'and live performance.\n\n'
            'He is the creator of Live Feedback, an experimental audio-visual space where sound, light, '
            'image, and performance are allowed to collide — each edition unfolding live, in a different '
            'place, at a different time, made to exist once.'
        ),
        'website': '',
        'order': 0,
    },
]


class Command(BaseCommand):
    help = 'Seed the database with Live Feedback data'

    def add_arguments(self, parser):
        parser.add_argument('--flush', action='store_true', help='Delete existing data and reseed')

    def handle(self, *args, **kwargs):
        if kwargs['flush']:
            Founder.objects.all().delete()
            self.stdout.write('Flushed existing data.')

        if Founder.objects.exists():
            self.stdout.write(self.style.WARNING('Data already exists. Run with --flush to reset.'))
            return

        for data in FOUNDERS:
            Founder.objects.create(**data)
            self.stdout.write(f'Created founder: {data["name"]}')

        self.stdout.write(self.style.SUCCESS('\nDone. Founder seeded.'))
