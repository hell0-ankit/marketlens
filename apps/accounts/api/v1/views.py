import json

from django.contrib.auth import authenticate, login as auth_login
from django.http import JsonResponse
from django.views.decorators.http import require_POST


def login(request):
    return JsonResponse(
        {
            "detail": "Login successful.",
            
        }
    )
def signup(request):
    return JsonResponse(
        {
            "detail": "Signup successful.",
            
        }
    )
def logout(request):
    return JsonResponse(
        {
            "detail": "Logout successful.",
            
        }
    )