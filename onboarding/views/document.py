from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from onboarding.models.document import Document
from onboarding.serializers.document import DocumentSerializer


class DocumentListCreateView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request):
        documents = Document.objects.filter(user=request.user)
        serializer = DocumentSerializer(documents, many=True)
        return Response(
            {
            "result": True,
            "msg": "Documents fetched successfully",
            "data": serializer.data
            }
        )

    def post(self, request):
        serializer = DocumentSerializer(
            data=request.data,
            context={"request": request}
        )

        if serializer.is_valid():
            file = request.FILES.get("file")

            serializer.save(
                user=request.user,
                original_filename=file.name if file else None
            )

            return Response(
                    {
                        "result": True,
                        "msg": "Document uploaded successfully",
                        "data": serializer.data
                    },
                    status=status.HTTP_201_CREATED
                )
        return Response(
            {
                "result": False,
                "msg": "Document upload failed",
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )
    
class DocumentDetailView(APIView):

    def delete(self, request, pk):
        try:
            document = Document.objects.get(pk=pk, user=request.user)
        except Document.DoesNotExist:
            return Response(
                {
                    "result": False,
                    "msg": "Document not found"
                },
                status=status.HTTP_404_NOT_FOUND
            )

        document.delete()
        return Response(
            {
                "result": True,
                "msg": "Document deleted successfully"
            },
            status=status.HTTP_204_NO_CONTENT
        )