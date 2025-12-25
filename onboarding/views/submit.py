from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.services.onboarding_status import get_onboarding_status

class OnboardingSubmitView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request):
        profile  = request.user.profile

        if profile.onboarding_submitted:
            return Response(
            {
                "result": True,
                "msg": "Onboarding is already complete.",
                "data": {}
            }
        )
        status_map = get_onboarding_status(request.user)

        required_steps = [
            ("personal_details", "Personal details are incomplete."),
            ("education_records", "Education records are incomplete."),
            ("work_history", "Work history is incomplete."),
            ("documents", "Required documents are missing."),
        ]

        for key,message in required_steps:
            if not status_map[key]:
                return Response(
                    {
                        "result": False,
                        "msg": f"Onboarding submission failed: {message}",
                        "data": {}
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )
            
        profile.onboarding_submitted = True
        profile.save()

        return Response(
            {
                "result": True,
                "msg": "Onboarding submitted successfully",
                "data": {}
            }
        )