from django.http import JsonResponse
from app.internal.models.admin_user import AdminUser


def me(request):
    user_id = request.GET.get('user_id')
    try:
        user = AdminUser.objects.get(telegram_user_id=user_id)
        return JsonResponse({
            "username": user.username,
            "phone_number": user.phone_number
        })
    except AdminUser.DoesNotExist:
        return JsonResponse({"error": "User not found"}, status=404)