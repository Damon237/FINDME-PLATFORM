from rest_framework import serializers
from .models import Service

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = "__all__"
        read_only_fields = ["provider", "created_at", "updated_at"]

    def create(self, validated_data):
        validated_data["provider"] = self.context["request"].user
        return super().create(validated_data)

