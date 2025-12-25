from rest_framework import serializers
from onboarding.models.document import Document

class DocumentSerializer(serializers.ModelSerializer):
    def create(self, validated_data):
        request = self.context.get("request")
        file = None
        if request:
            file = request.FILES.get("file")
        if file:
            validated_data["original_filename"] = file.name
        return super().create(validated_data)

    class Meta:
        model = Document
        fields = (
            "id",
            "file",
            "uploaded_at",
            "document_type",
            "original_filename",
        )

        read_only_fields = ("uploaded_at", "original_filename")

        def validate_file(self, file):

            max_file_size = 5 * 1024 * 1024  # 5 MB

            if file.size > max_file_size:
                raise serializers.ValidationError("File size exceeds the maximum limit of 5 MB.")
            
            allowed_types = [
                "application/pdf",
                "image/jpeg",
                "image/png",
                "application/msword",
                "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            ]

            if file.content_type not in allowed_types:
                raise serializers.ValidationError("Unsupported file type.")
            
            return file