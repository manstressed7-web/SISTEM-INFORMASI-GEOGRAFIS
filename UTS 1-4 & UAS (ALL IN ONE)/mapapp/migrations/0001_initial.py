from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Facility",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("category", models.CharField(choices=[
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
                ], max_length=50)),
                ("latitude", models.FloatField()),
                ("longitude", models.FloatField()),
            ],
        ),
        migrations.CreateModel(
            name="MapDrawing",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120)),
                ("drawing_type", models.CharField(choices=[("polygon", "Polygon"), ("polyline", "Polyline")], max_length=20)),
                ("coordinates", models.JSONField()),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]
