from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.personal import PersonalDetails
from onboarding.serializers.personal import PersonalDetailsSerializer

class PersonalDetailsView(APIView):

    """
    Handles GET and POST for Personal Details.
    One-to-one relationship with User.

    """

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            peersonal_details = request.user.personal_details
        except PersonalDetails.DoesNotExist:
            return Response(
                {
                    "result": False,
                    "msg": "Personal details not found.",
                    "data": None
                },
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = PersonalDetailsSerializer(peersonal_details)
        return Response(
            {
                "result": True,
                "msg": "Personal details retrieved successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )
    
    def post(self, request):
        instance = getattr(request.user, "personal_details", None)

        serializer = PersonalDetailsSerializer(
            instance=instance,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(
                {
                    "result": True,
                    "msg": "Personal details saved successfully.",
                    "data": serializer.data
                },
                status=status.HTTP_200_OK
            )
        return Response(
            {
                "result": False,
                "msg": "Error saving personal details.",
                "data": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )