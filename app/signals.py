from ast import Raise
from django.db.models.signals import post_save,pre_delete,pre_save,post_delete
from django.dispatch import receiver
from django.contrib.auth.models import User
from django.forms import ValidationError
from .models import User
from rest_framework.response import Response

@receiver(pre_save, sender=User)
def test_pre_save(sender, instance, **kwargs):
    print("====== PRE_SAVE SIGNAL ======")

    print("Sender:", sender)
    if(instance.id is None):
         raise ValidationError("first_name is required")

    print("\n--- Instance fields BEFORE save ---")
    for field in instance._meta.fields:
        field_name = field.name
        field_value = getattr(instance, field_name)
        print(f"{field_name}: {field_value}")

    print("\n--- Instance ID ---")
    print("ID:", instance.id)

    print("\n--- Extra kwargs ---")
    print(kwargs)

    print("==============================")

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    print("====== SIGNAL FIRED ======")

    print("Sender:", sender)
    print("Created:", created)

    print("\n--- Instance (repr) ---")
    print(instance)

    print("\n--- Instance __dict__ ---")
    print(instance.__dict__)

    print("\n--- Model fields & values ---")
    for field in instance._meta.fields:
        field_name = field.name
        field_value = getattr(instance, field_name)
        print(f"{field_name}: {field_value}")

    print("\n--- Extra kwargs ---")
    print(kwargs)

    print("=========================")
    if created:
        pass
