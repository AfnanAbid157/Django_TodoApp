from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Task
from django.views.decorators.csrf import csrf_exempt
import json

def index(request):
    tasks = Task.objects.all().order_by("-created_at")
    return render(request, "website/index.html", {"tasks": tasks})


def add_task(request):
    title = request.POST.get("title")
    task = Task.objects.create(title=title)
    return JsonResponse({"id": task.id, "title": task.title})


def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.title = request.POST.get("title")
    task.save()
    return JsonResponse({"success": True})


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return JsonResponse({"success": True})



@csrf_exempt
def update_order(request):
    data = json.loads(request.body)
    order_list = data.get("order")

    for index, task_id in enumerate(order_list):
        Task.objects.filter(id=task_id).update(order=index)

    return JsonResponse({"success": True})