from rest_framework import serializers
from .models import *



class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ["username", "balance"]




class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ["id", "title", "amount", "type", "created_at"]
        read_only_fields = ["id", "created_at"]



