from rest_framework import serializers
from .models import CreditApplication

class CreditApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditApplication
        fields = '__all__'