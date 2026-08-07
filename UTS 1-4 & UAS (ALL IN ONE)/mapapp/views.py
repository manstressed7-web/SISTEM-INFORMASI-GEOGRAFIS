import json
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST
from .models import Facility, MapDrawing


def map_view(request):
    facilities = list(
        Facility.objects.values("id", "name", "category", "latitude", "longitude")
    )
    drawings = list(
        MapDrawing.objects.values("id", "name", "drawing_type", "coordinates", "color", "created_at")
    )
    return render(
        request,
        "mapapp/map.html",
        {
            "facilities_json": json.dumps(facilities),
            "drawings_json": json.dumps(drawings, default=str),
        },
    )


@require_POST
def save_drawing(request):
    try:
        data = json.loads(request.body)
        name = str(data.get("name", "")).strip()
        drawing_type = data.get("drawing_type")
        coordinates = data.get("coordinates")
        color = str(data.get("color", "#3388ff")).strip()

        if not name:
            return JsonResponse({"success": False, "message": "Nama gambar wajib diisi."}, status=400)

        if drawing_type not in ("polygon", "polyline"):
            return JsonResponse({"success": False, "message": "Tipe gambar tidak valid."}, status=400)

        if not coordinates:
            return JsonResponse({"success": False, "message": "Koordinat kosong."}, status=400)

        if not color.startswith("#") or len(color) != 7:
            return JsonResponse({"success": False, "message": "Format warna tidak valid."}, status=400)

        drawing = MapDrawing.objects.create(
            name=name,
            drawing_type=drawing_type,
            coordinates=coordinates,
            color=color,
        )

        return JsonResponse({
            "success": True,
            "message": "Gambar berhasil disimpan.",
            "drawing": {
                "id": drawing.id,
                "name": drawing.name,
                "drawing_type": drawing.drawing_type,
                "coordinates": drawing.coordinates,
                "color": drawing.color,
            },
        })
    except Exception as exc:
        return JsonResponse({"success": False, "message": str(exc)}, status=400)


@require_POST
def delete_drawing(request, drawing_id):
    drawing = get_object_or_404(MapDrawing, id=drawing_id)
    drawing.delete()
    return JsonResponse({"success": True})


@require_POST
def update_drawing_color(request, drawing_id):
    drawing = get_object_or_404(MapDrawing, id=drawing_id)

    try:
        data = json.loads(request.body)
        color = str(data.get("color", "")).strip()

        if not color.startswith("#") or len(color) != 7:
            return JsonResponse(
                {"success": False, "message": "Format warna tidak valid."},
                status=400,
            )

        drawing.color = color
        drawing.save(update_fields=["color"])

        return JsonResponse({
            "success": True,
            "message": "Warna berhasil disimpan.",
            "color": drawing.color,
        })
    except Exception as exc:
        return JsonResponse(
            {"success": False, "message": str(exc)},
            status=400,
        )
