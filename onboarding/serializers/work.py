from rest_framework import serializers
from datetime import datetime
from onboarding.models.work import WorkHistory

class WorkHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkHistory
        exclude = ("user",)

    def validate(self,attrs):
        instance = self.instance

        start = attrs.get(
            "start_date", 
            instance.start_date if instance else None
        )

        end = attrs.get(
            "end_date", 
            instance.end_date if instance else None
        )

        is_current = attrs.get(
            "is_current", 
            instance.is_current if instance else False
        )

        # ---- DATE LOGIC ----
        if end and start and end < start:
            raise serializers.ValidationError(
                {
                    "end_date": "End date cannot be earlier than start date."
                }
            )
        
        # ---- CURRENT JOB RULE ----
        if is_current:
            qs = WorkHistory.objects.filter(
                user=self.context['request'].user,
                is_current=True
            )
            if instance:
                qs = qs.exclude(pk=instance.pk)
            
            if qs.exists():
                raise serializers.ValidationError(
                    {
                        "is_current": "You can only have one current job."
                    }
                )
            
            if end is not None:
                raise serializers.ValidationError(
                    {
                        "end_date": "Current job cannot have an end date."
                    }
                )
            
            return attrs