from rest_framework import serializers
from datetime import datetime
from onboarding.models.education import EducationRecord


class EducationRecordSerializer(serializers.ModelSerializer):

    class Meta:
        model = EducationRecord
        exclude = ("user",)

    def validate(self, attrs):
        instance = self.instance
        level = attrs.get(
            "education_level",
            instance.education_level if instance else None
        )

        # ----- YEAR VALIDATION -----
        year = attrs.get(
            "year_of_completion",
            instance.year_of_completion if instance else None
        )
        if year is not None:
            current_year = datetime.now().year

            if year < 1950 or year > current_year + 5:
                raise serializers.ValidationError({
                    "year_of_completion": "Year must be between 1950 and near future."
                })

        # ----- UG / PG STRICT VALIDATION -----
        if level in ("UG", "PG"):
            missing = []

            for field in ("specialization", "college_name", "university_name"):
                value = attrs.get(
                    field,
                    getattr(instance, field) if instance else None
                )
                if value in (None, ""):
                    missing.append(field)

            if missing:
                raise serializers.ValidationError({
                    field: f"{field} is required for {level} education."
                    for field in missing
                })

        # ----- 10th / 12th STRICT VALIDATION -----
        if level in ("10th", "12th"):
            board = attrs.get(
                "board",
                instance.board if instance else None
            )
            if board in (None, ""):
                raise serializers.ValidationError({
                    "board": "Board is required for 10th and 12th education."
                })

        return attrs
