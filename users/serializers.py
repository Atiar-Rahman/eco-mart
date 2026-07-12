from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer
from rest_framework import serializers
from users.models import Role, Permission, VendorProfile, CustomerProfile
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


class PermissionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ['id','name','codename']
    

class RoleSerialzier(serializers.ModelSerializer):
    permissions = PermissionsSerializer(many=True, read_only=True)
    
    class Meta:
        model = Role
        fields = ['id','name','description','permissions']
        read_only_fields = ['permissions']
    


class VendorProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = VendorProfile
        fields = ['id','user', 'shop_name','shop_address','logo','phone','verified', 'created_at','updated_at']
        read_only_fields = ['id','user','verified','created_at','updated_at']
        
    
    def create(self, validated_data):
        user = self.context['request'].user
        
        return VendorProfile.objects.create(user = user, **validated_data)


class CustomerProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerProfile
        fields= ['id','user','date_of_birth','phone','created_at','updated_at']
        read_only_fields = ['id','user','created_at','updated_at']
    
    def create(self, validated_data):
        user = self.context['request'].user
        
        return CustomerProfile.objects.create(user = user, **validated_data)
    