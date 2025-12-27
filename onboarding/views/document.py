from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.document import Document
from onboarding.serializers.document import DocumentSerializer
from onboarding.permissions import IsOnboardingNotSubmitted

class DocumentListCreateView(generics.ListCreateAPIView):
    """
    API view to list all documents or upload a new one.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = DocumentSerializer

    def get_queryset(self):
        return Document.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            "result": True,
            "msg": "Documents fetched successfully",
            "data": serializer.data
        })

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            file = request.FILES.get("file")
            serializer.save(
                user=request.user,
                original_filename=file.name if file else None
            )
            return Response({
                "result": True,
                "msg": "Document uploaded successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
        
        return Response({
            "result": False,
            "msg": "Document upload failed",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

class DocumentDetailView(generics.DestroyAPIView):
    """
    API view to delete a specific document.
    """
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsOnboardingNotSubmitted]
    serializer_class = DocumentSerializer

    def get_queryset(self):
        return Document.objects.filter(user=self.request.user)

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return Response({
            "result": True,
            "msg": "Document deleted successfully"
        }, status=status.HTTP_204_NO_CONTENT)
