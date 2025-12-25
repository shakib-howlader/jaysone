from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.services.onboarding_status import get_onboarding_status

class OnboardingStatusView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        status_map = get_onboarding_status(request.user)
        is_complete = all(status_map.values())


        return Response(
            {
                "result": True,
                "msg": "Onboarding status fetched successfully",
                "data": {
                    **status_map,
                    "is_complete": is_complete
                }
            }
        )