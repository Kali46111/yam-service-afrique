from rest_framework import serializers
from .models import User, Company
class CompanySerializer(serializers.ModelSerializer):
    class Meta: model = Company; fields = ['id','name','description','country']
class UserSerializer(serializers.ModelSerializer):
    company = CompanySerializer(required=False)
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['id','username','email','password','company','phone','country','is_vendor']
    def create(self, validated_data):
        company_data = validated_data.pop('company', None)
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        if company_data:
            company = Company.objects.create(**company_data)
            user.company = company
            user.save()
        return user
