from rest_framework.response import Response
from rest_framework import status

def block_if_submitted(user):
    if user.profile.onboarding_submitted:
        return Response(
            {
                "result": False,
                "msg": "Onboarding already submitted.",
                "data": None
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    return None