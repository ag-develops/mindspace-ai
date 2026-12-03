from django.conf import settings
from django.db import models
class Conversation(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='conversations'); title=models.CharField(max_length=160,default='New conversation'); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=['-updated_at']
class Message(models.Model):
 ROLE_CHOICES=[('user','User'),('assistant','Assistant')]
 conversation=models.ForeignKey(Conversation,on_delete=models.CASCADE,related_name='messages'); role=models.CharField(max_length=12,choices=ROLE_CHOICES); content=models.TextField(max_length=12000); created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['created_at']
class Memory(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='memories'); category=models.CharField(max_length=60,default='reflection'); content=models.CharField(max_length=500); status=models.CharField(max_length=12,choices=[('pending','Pending'),('approved','Approved'),('rejected','Rejected')],default='pending'); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=['-updated_at']
class MoodEntry(models.Model):
 MOODS=[(x,x.title()) for x in ['calm','happy','anxious','sad','stressed','lonely','motivated','frustrated','confused']]
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='mood_entries'); mood=models.CharField(max_length=20,choices=MOODS); intensity=models.PositiveSmallIntegerField(default=3); notes=models.CharField(max_length=1000,blank=True); created_at=models.DateTimeField(auto_now_add=True)
 class Meta: ordering=['-created_at']
class JournalEntry(models.Model):
 user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name='journal_entries'); title=models.CharField(max_length=160,blank=True); content=models.TextField(max_length=12000); created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
 class Meta: ordering=['-updated_at']
