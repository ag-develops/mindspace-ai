import json
from django.contrib.auth import get_user_model
from django.db import transaction
from django.http import HttpResponse
from django.utils import timezone
from rest_framework import generics,permissions,status,viewsets
from rest_framework.authtoken.models import Token
from rest_framework.decorators import action,api_view,permission_classes
from rest_framework.response import Response
from .models import Conversation,Message,Memory,MoodEntry,JournalEntry
from .serializers import RegisterSerializer,UserSerializer,ConversationSerializer,MessageSerializer,MemorySerializer,MoodSerializer,JournalSerializer
from .ai import generate_reply
User=get_user_model()
class RegisterView(generics.CreateAPIView):
 queryset=User.objects.all(); serializer_class=RegisterSerializer; permission_classes=[permissions.AllowAny]
 def create(self,request,*args,**kwargs):
  s=self.get_serializer(data=request.data);s.is_valid(raise_exception=True);u=s.save();t,_=Token.objects.get_or_create(user=u);return Response({'token':t.key,'user':UserSerializer(u).data},status=status.HTTP_201_CREATED)
@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login_view(request):
 from django.contrib.auth import authenticate
 u=authenticate(username=request.data.get('username'),password=request.data.get('password'))
 if not u:return Response({'detail':'Invalid username or password.'},status=400)
 t,_=Token.objects.get_or_create(user=u);return Response({'token':t.key,'user':UserSerializer(u).data})
@api_view(['POST'])
def logout_view(request): request.auth.delete();return Response(status=204)
@api_view(['GET'])
def me_view(request): return Response(UserSerializer(request.user).data)
class ConversationViewSet(viewsets.ModelViewSet):
 serializer_class=ConversationSerializer
 def get_queryset(self):return Conversation.objects.filter(user=self.request.user).prefetch_related('messages')
 def perform_create(self,serializer):serializer.save(user=self.request.user)
 @action(detail=True,methods=['post'],url_path='messages')
 def send_message(self,request,pk=None):
  c=self.get_object();content=str(request.data.get('content','')).strip()
  if not content or len(content)>4000:return Response({'detail':'Message must contain 1–4000 characters.'},status=400)
  with transaction.atomic():
   um=Message.objects.create(conversation=c,role='user',content=content);recent=list(c.messages.order_by('-created_at')[:12])[::-1];history=[{'role':m.role,'content':m.content} for m in recent if m.id!=um.id];mem=list(request.user.memories.filter(status='approved').values_list('content',flat=True)[:8]);answer=generate_reply(content,mem,history);am=Message.objects.create(conversation=c,role='assistant',content=answer)
   if c.title=='New conversation':c.title=content[:52];c.save(update_fields=['title','updated_at'])
  return Response({'user_message':MessageSerializer(um).data,'assistant_message':MessageSerializer(am).data})
class MemoryViewSet(viewsets.ModelViewSet):
 serializer_class=MemorySerializer
 def get_queryset(self):return Memory.objects.filter(user=self.request.user)
 def perform_create(self,s):s.save(user=self.request.user,status='pending')
 @action(detail=True,methods=['post'])
 def approve(self,request,pk=None):m=self.get_object();m.status='approved';m.save();return Response(self.get_serializer(m).data)
 @action(detail=True,methods=['post'])
 def reject(self,request,pk=None):m=self.get_object();m.status='rejected';m.save();return Response(self.get_serializer(m).data)
class MoodViewSet(viewsets.ModelViewSet):
 serializer_class=MoodSerializer
 def get_queryset(self):return MoodEntry.objects.filter(user=self.request.user)
 def perform_create(self,s):s.save(user=self.request.user)
class JournalViewSet(viewsets.ModelViewSet):
 serializer_class=JournalSerializer
 def get_queryset(self):return JournalEntry.objects.filter(user=self.request.user)
 def perform_create(self,s):s.save(user=self.request.user)
@api_view(['GET'])
def insights_view(request):return Response({'moods':list(request.user.mood_entries.order_by('-created_at')[:14].values('mood','intensity','created_at')),'approved_memory_count':request.user.memories.filter(status='approved').count(),'journal_entry_count':request.user.journal_entries.count(),'note':'Activity summaries, not clinical assessments.'})
@api_view(['GET'])
def export_view(request):
 data={'user':UserSerializer(request.user).data,'conversations':ConversationSerializer(Conversation.objects.filter(user=request.user).prefetch_related('messages'),many=True).data,'memories':MemorySerializer(request.user.memories.all(),many=True).data,'moods':MoodSerializer(request.user.mood_entries.all(),many=True).data,'journal':JournalSerializer(request.user.journal_entries.all(),many=True).data,'exported_at':timezone.now().isoformat()};r=HttpResponse(json.dumps(data,default=str,indent=2),content_type='application/json');r['Content-Disposition']='attachment; filename="mindspace-data-export.json"';return r
@api_view(['POST'])
def delete_account_view(request):
 if request.data.get('confirmation')!='DELETE':return Response({'detail':'Send confirmation="DELETE" to permanently delete your account.'},status=400)
 request.user.delete();return Response({'detail':'Account deletion completed.'})
