from rest_framework import serializers
from .models import tbl1_user

class userserializer(serializers.ModelSerializer):
    class Meta:    
        model = tbl1_user
        fields = '__all__'