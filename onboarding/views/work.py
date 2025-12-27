from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.work import WorkHistory
from onboarding.serializers.work import WorkHistorySerializer
from onboarding.permissions import IsOnboardingNotSubmitted

class WorkHistoryListCreateView(generics.ListCreateAPIView):
    """
    View to list all work history entries or create a new one.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = WorkHistorySerializer

    def get_queryset(self):
        return WorkHistory.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "result": True,
            "msg": f"Found {queryset.count()} work history entries.",
            "data": serializer.data,
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response({
                "result": True,
                "msg": "Work history entry created successfully.",
                "data": serializer.data,
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "result": False,
            "msg": "Failed to create work history entry.",
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

class WorkHistoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    View to retrieve, update, or delete a specific work history entry.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = WorkHistorySerializer

    def get_queryset(self):
        return WorkHistory.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)
        return Response({
            "result": True,
            "msg": "Work history entry retrieved successfully.",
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
                "msg": "Work history entry updated successfully.",
                "data": serializer.data,
            })
        return Response({
            "result": False,
            "msg": "Failed to update work history entry.",
            "errors": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response({
            "result": True,
            "msg": "Work history entry deleted successfully.",
        }, status=status.HTTP_204_NO_CONTENT)
