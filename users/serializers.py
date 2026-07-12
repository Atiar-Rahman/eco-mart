from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer
from rest_framework import serializers
class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ['id', 'email', 'password', 'first_name', 'last_name','address','role','created_at','updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        
        
        
        

class UserSerializer(BaseUserSerializer):
    full_name = serializers.SerializerMethodField()
    class Meta(BaseUserSerializer.Meta):
        ref_name = 'custom_userserializer'
        fields = ['id', 'email', 'first_name', 'last_name','address','role','created_at','updated_at','full_name']
        read_only_fields = ['id', 'created_at', 'updated_at']
        
        
    
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    