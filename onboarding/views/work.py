from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.work import WorkHistory
from onboarding.serializers.work import WorkHistorySerializer

class WorkHistoryListCreateView(APIView):
    """
    View to list all work history entries or create a new one.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        List all work history entries for the authenticated user.
        """
        records = WorkHistory.objects.filter(user=request.user)
        serializer = WorkHistorySerializer(records, many=True)

        return Response(
            {
                "results": True,
                "msg": f"Found {len(records)} work history entries.",
                "data": serializer.data,
            }
        )

    def post(self, request):
        """
        Create a new work history entry for the authenticated user.
        """
        serializer = WorkHistorySerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(
                {
                    "results": True,
                    "msg": "Work history entry created successfully.",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(
                {
                    "results": True,
                    "msg": "Work history entry created successfully.",
                    "data": serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(
            {
                "results": False,
                "msg": "Failed to create work history entry.",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    
class WorkHistoryDetailView(APIView):
    """
    View to retrieve, update, or delete a specific work history entry.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            return WorkHistory.objects.get(pk=pk, user=user)
        except WorkHistory.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Retrieve a specific work history entry.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response(
                {
                    "results": False,
                    "msg": "Work history entry not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = WorkHistorySerializer(record)
        return Response(
            {
                "results": True,
                "msg": "Work history entry retrieved successfully.",
                "data": serializer.data
            }
        )
    
    def put(self, request, pk):
        """
        Update a specific work history entry.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response(
                {
                    "results": False,
                    "msg": "Work history entry not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = WorkHistorySerializer(
            record,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():
            serializer.save()
            return Response(
                {
                    "results": True,
                    "msg": "Work history entry updated successfully.",
                    "data": serializer.data
                }
            )

        return Response(
            {
                "results": False,
                "msg": "Failed to update work history entry.",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    
    def delete(self, request, pk):
        """
        Delete a specific work history entry.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response(
                {
                    "results": False,
                    "msg": "Work history entry not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )

        record.delete()
        return Response(
            {
                "results": True,
                "msg": "Work history entry deleted successfully."
            },
            status=status.HTTP_204_NO_CONTENT
        )