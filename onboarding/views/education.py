from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.education import EducationRecord
from onboarding.serializers.education import EducationRecordSerializer

class EducationRecordListCreateView(APIView):
    """
    API view to list all education records or create a new one.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        """
        List all education records for the authenticated user.
        """
        records = EducationRecord.objects.filter(user=request.user)
        serializer = EducationRecordSerializer(records, many=True)

        return Response(
            {
                "result": True,
                "msg": f"Found {len(records)} education records.",
                "data": serializer.data,
            }
            )

    def post(self, request):
        """
        Create a new education record for the authenticated user.
        """
        serializer = EducationRecordSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response({
                "result": True,
                "msg": "Education record created successfully.",
                "data": serializer.data,
            },
            status=status.HTTP_201_CREATED)
        

        return Response({
            "result": False,
            "msg": "Failed to create education record.",
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)
    

class EducationRecordDetailView(APIView):
    """
    API view to retrieve, update, or delete a specific education record.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get_object(self, pk, user):
        try:
            return EducationRecord.objects.get(pk=pk, user=user)
        except EducationRecord.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Retrieve a specific education record.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response({
                "result": False,
                "msg": "Education record not found.",
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = EducationRecordSerializer(record)
        return Response({
            "result": True,
            "msg": "Education record retrieved successfully.",
            "data": serializer.data,
        })

    def put(self, request, pk):
        """
        Update a specific education record.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response({
                "result": False,
                "msg": "Education record not found.",
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = EducationRecordSerializer(record, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "result": True,
                "msg": "Education record updated successfully.",
                "data": serializer.data,
            })

        return Response({
            "result": False,
            "msg": "Failed to update education record.",
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Delete a specific education record.
        """
        record = self.get_object(pk, request.user)
        if not record:
            return Response({
                "result": False,
                "msg": "Education record not found.",
            }, status=status.HTTP_404_NOT_FOUND)

        record.delete()
        return Response({
            "result": True,
            "msg": "Education record deleted successfully.",
        }, status=status.HTTP_204_NO_CONTENT)