import json
from django.http import JsonResponse, HttpResponseNotAllowed, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Task

@csrf_exempt
def tasks_view(request):
    # GET -> lista zadań
    if request.method == "GET":
        data = list(Task.objects.values("id", "title", "done"))
        return JsonResponse({"tasks": data})

    # POST -> tworzenie zadania
    if request.method == "POST":
        try:
            body = json.loads(request.body.decode("utf-8"))
            title = body.get("title", "").strip()
            if not title:
                return JsonResponse({"error": "title is required"}, status=400)
            t = Task.objects.create(title=title)
            return JsonResponse({"id": t.id, "title": t.title, "done": t.done}, status=201)
        except json.JSONDecodeError:
            return JsonResponse({"error": "invalid json"}, status=400)

    return HttpResponseNotAllowed(["GET", "POST"])


@csrf_exempt
def task_done(request, id):
    # PATCH -> ustaw done = True
    if request.method == "PATCH":
        updated = Task.objects.filter(id=id).update(done=True)
        if updated:
            return JsonResponse({"id": id, "done": True})
        return JsonResponse({"error": "not found"}, status=404)
    return HttpResponseNotAllowed(["PATCH"])


@csrf_exempt
def task_delete(request, id):
    # DELETE -> usuń zadanie
    if request.method == "DELETE":
        deleted, _ = Task.objects.filter(id=id).delete()
        if deleted:
            return JsonResponse({"deleted": True})
        return JsonResponse({"error": "not found"}, status=404)
    return HttpResponseNotAllowed(["DELETE"])
