from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.education import EducationRecord
from onboarding.serializers.education import EducationRecordSerializer
from onboarding.permissions import IsOnboardingNotSubmitted

class EducationRecordListCreateView(generics.ListCreateAPIView):
    """
    API view to list all education records or create a new one.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = EducationRecordSerializer

    def get_queryset(self):
        return EducationRecord.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "result": True,
            "msg": f"Found {queryset.count()} education records.",
            "data": serializer.data,
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response({
                "result": True,
                "msg": "Education record created successfully.",
                "data": serializer.data,
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "result": False,
            "msg": "Failed to create education record.",
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

class EducationRecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update, or delete a specific education record.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = EducationRecordSerializer

    def get_queryset(self):
        return EducationRecord.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "result": True,
            "msg": "Education record retrieved successfully.",
            "data": serializer.data,
        })

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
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

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response({
            "result": True,
            "msg": "Education record deleted successfully.",
        }, status=status.HTTP_204_NO_CONTENT)
