from django.contrib.auth import get_user_model
from rest_framework import serializers
from .models import Conversation,Message,Memory,MoodEntry,JournalEntry
User=get_user_model()
class RegisterSerializer(serializers.ModelSerializer):
 password=serializers.CharField(write_only=True,min_length=10)
 class Meta: model=User; fields=['id','username','email','password']
 def create(self,validated_data): return User.objects.create_user(**validated_data)
class UserSerializer(serializers.ModelSerializer):
 class Meta: model=User; fields=['id','username','email']
class MessageSerializer(serializers.ModelSerializer):
 class Meta: model=Message; fields=['id','role','content','created_at']; read_only_fields=['id','role','created_at']
class ConversationSerializer(serializers.ModelSerializer):
 messages=MessageSerializer(many=True,read_only=True)
 class Meta: model=Conversation; fields=['id','title','created_at','updated_at','messages']; read_only_fields=['id','created_at','updated_at','messages']
class MemorySerializer(serializers.ModelSerializer):
 class Meta: model=Memory; fields=['id','category','content','status','created_at','updated_at']; read_only_fields=['id','status','created_at','updated_at']
class MoodSerializer(serializers.ModelSerializer):
 class Meta: model=MoodEntry; fields=['id','mood','intensity','notes','created_at']; read_only_fields=['id','created_at']
class JournalSerializer(serializers.ModelSerializer):
 class Meta: model=JournalEntry; fields=['id','title','content','created_at','updated_at']; read_only_fields=['id','created_at','updated_at']
