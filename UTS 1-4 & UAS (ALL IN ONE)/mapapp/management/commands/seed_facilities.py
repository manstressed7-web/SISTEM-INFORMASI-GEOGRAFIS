from django.core.management.base import BaseCommand
from mapapp.models import Facility

FACILITIES = [
    ("Charité – Universitätsmedizin Berlin", "Rumah Sakit", 52.5260, 13.3777),
    ("Berlin Metropolitan School", "Sekolah", 52.5060, 13.3760),
    ("Humboldt-Universität zu Berlin", "Universitas", 52.5176, 13.3932),
    ("Polizei Berlin – Abschnitt 32", "Kantor Polisi", 52.5076, 13.3903),
    ("Feuerwache Tiergarten", "Pemadam Kebakaran", 52.5165, 13.3480),
    ("Großer Tiergarten", "Taman", 52.5145, 13.3501),
    ("Berlin Hauptbahnhof", "Stasiun", 52.5251, 13.3694),
    ("Flughafen Berlin Brandenburg", "Bandara", 52.3667, 13.5033),
    ("Neues Museum", "Museum", 52.5200, 13.3969),
    ("Markthalle Neun", "Pasar", 52.5016, 13.4287),
]

class Command(BaseCommand):
    help = "Mengisi database dengan 10 fasilitas Berlin"

    def handle(self, *args, **options):
        created = 0
        updated = 0

        for name, category, lat, lng in FACILITIES:
            obj, was_created = Facility.objects.update_or_create(
                category=category,
                defaults={
                    "name": name,
                    "latitude": lat,
                    "longitude": lng,
                },
            )
            if was_created:
                created += 1
            else:
                updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Berhasil! {created} fasilitas dibuat, {updated} fasilitas diperbarui."
            )
        )
