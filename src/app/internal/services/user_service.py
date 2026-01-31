from django.db import transaction
from django.db import IntegrityError
from asgiref.sync import sync_to_async

from app.internal.models.admin_user import AdminUser


@sync_to_async
def save_user_info(user_id, username):
    try:
        with transaction.atomic():
            user, created = AdminUser.objects.get_or_create(username=username, id=user_id)
            if created:
                user.save()
    except IntegrityError as e:
        print(f"Error creating user: {e}")


@sync_to_async
def save_user_phone(user_id, phone_number):
    try:
        user = AdminUser.objects.get(id=user_id)
        if hasattr(user, 'profile'):
            user.profile.phone_number = phone_number
            user.profile.save()
        else:
            print("Profile not found.")
    except AdminUser.DoesNotExist:
        print("User not found.")


@sync_to_async
def get_user_info(user_id):
    try:
        user = AdminUser.objects.get(id=user_id)
        if hasattr(user, 'profile'):
            return f"Username: {user.username}, Phone: {user.profile.phone_number}"
        else:
            return "Profile not found."
    except AdminUser.DoesNotExist:
        return "User not found."
