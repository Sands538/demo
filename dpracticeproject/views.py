from django.http import JsonResponse


def home(request):
    return JsonResponse("welcome to project", safe = False)