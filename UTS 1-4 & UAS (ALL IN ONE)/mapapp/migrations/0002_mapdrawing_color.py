from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ("mapapp", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="mapdrawing",
            name="color",
            field=models.CharField(default="#3388ff", max_length=7),
        ),
    ]
