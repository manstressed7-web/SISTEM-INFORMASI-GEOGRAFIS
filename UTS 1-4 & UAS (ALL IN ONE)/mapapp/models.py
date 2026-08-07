from django.db import models

class Facility(models.Model):
    CATEGORY_CHOICES = [
        ("Rumah Sakit", "Rumah Sakit"),
        ("Sekolah", "Sekolah"),
        ("Universitas", "Universitas"),
        ("Kantor Polisi", "Kantor Polisi"),
        ("Pemadam Kebakaran", "Pemadam Kebakaran"),
        ("Taman", "Taman"),
        ("Stasiun", "Stasiun"),
        ("Bandara", "Bandara"),
        ("Museum", "Museum"),
        ("Pasar", "Pasar"),
    ]

    name = models.CharField(max_length=120)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return f"{self.name} - {self.category}"


class MapDrawing(models.Model):
    DRAWING_TYPES = [
        ("polygon", "Polygon"),
        ("polyline", "Polyline"),
    ]

    name = models.CharField(max_length=120)
    drawing_type = models.CharField(max_length=20, choices=DRAWING_TYPES)
    coordinates = models.JSONField()
    color = models.CharField(max_length=7, default="#3388ff")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.drawing_type})"
