from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer, UserSerializer as BaseUserSerializer

class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ['id', 'email', 'password', 'first_name', 'last_name','address','role','created_at','updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        

class UserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
        ref_name = 'custom_userserializer'
        fields = ['id', 'email', 'first_name', 'last_name','address','role','created_at','updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']