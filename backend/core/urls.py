from django.urls import path,include
from rest_framework.routers import DefaultRouter
from .views import RegisterView,login_view,logout_view,me_view,insights_view,export_view,delete_account_view,ConversationViewSet,MemoryViewSet,MoodViewSet,JournalViewSet
router=DefaultRouter();router.register('conversations',ConversationViewSet,basename='conversation');router.register('memories',MemoryViewSet,basename='memory');router.register('moods',MoodViewSet,basename='mood');router.register('journal',JournalViewSet,basename='journal')
urlpatterns=[path('auth/register/',RegisterView.as_view()),path('auth/login/',login_view),path('auth/logout/',logout_view),path('auth/me/',me_view),path('insights/',insights_view),path('privacy/export/',export_view),path('privacy/delete-account/',delete_account_view),path('',include(router.urls))]
