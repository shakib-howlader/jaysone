from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.personal import PersonalDetails
from onboarding.serializers.personal import PersonalDetailsSerializer
from onboarding.permissions import IsOnboardingNotSubmitted

class PersonalDetailsView(generics.RetrieveUpdateAPIView):
    """
    Handles GET and POST (via PUT/PATCH internal mapping) for Personal Details.
    One-to-one relationship with User.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = PersonalDetailsSerializer

    def get_object(self):
        try:
            return self.request.user.personal_details
        except PersonalDetails.DoesNotExist:
            return None

    def get(self, request, *args, **kwargs):
        instance = self.get_object()
        if not instance:
            return Response(
                {
                    "result": False,
                    "msg": "Personal details not found.",
                    "data": None
                },
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = self.get_serializer(instance)
        return Response(
            {
                "result": True,
                "msg": "Personal details retrieved successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )

    def post(self, request, *args, **kwargs):
        """
        Map POST to Update logic since it's a 1-to-1 relationship.
        If it doesn't exist, create it.
        """
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=True)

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