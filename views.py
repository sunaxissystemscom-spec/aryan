from django.http import JsonResponse
from .validators import run_validators

def login_view(request):
    import json
    data=json.loads(request.body)
    password=data.get("password","")

    error=run_validators(password)
    if error:
        return JsonResponse({"message": error})
    return JsonResponse({"message": "Login Successful"})
