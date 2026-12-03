from django.contrib import admin
from .models import Conversation, Message, Memory, MoodEntry, JournalEntry
admin.site.register([Conversation, Message, Memory, MoodEntry, JournalEntry])
