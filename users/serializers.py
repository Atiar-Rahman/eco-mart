from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer
from rest_framework import serializers
from users.models import Role
from django.contrib.auth import get_user_model


User = get_user_model()


class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ['id', 'email', 'password', 'first_name', 'last_name','address','created_at','updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def create(self, validated_data):

        password = validated_data.pop("password")

        user = User.objects.create_user(
            password=password,
            **validated_data
        )

        customer_role = Role.objects.get(
            name="customer"
        )

        user.roles.add(customer_role)

        return user
        
        
        
        

class UserSerializer(BaseUserSerializer):
    full_name = serializers.SerializerMethodField()
    class Meta(BaseUserSerializer.Meta):
        ref_name = 'custom_userserializer'
        fields = ['id', 'email', 'first_name', 'last_name','address','roles','created_at','updated_at','full_name']
        read_only_fields = ['id', 'created_at', 'updated_at']
        
        
    
    def get_full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    
    

class RoleSerialzier(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['id','name','description','permissions']
        read_only_fields = ['permissions']