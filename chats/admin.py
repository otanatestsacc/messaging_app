from django.contrib import admin
from .models import Conversation, Message

@admin.register(Conversation)
class ConversationAdmin(admin.ModelAdmin):
    list_display = ['id', 'created_at', 'updated_at']  # Changed from 'conversation_id' to 'id'
    list_filter = ['created_at', 'updated_at']
    search_fields = ['id']
    
    # If you want to show participants
    def get_participants(self, obj):
        return ", ".join([user.username for user in obj.participants.all()])
    get_participants.short_description = 'Participants'
    
    # Add get_participants to list_display if you want to see participants
    # list_display = ['id', 'get_participants', 'created_at', 'updated_at']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['id', 'sender', 'conversation', 'timestamp', 'is_read']  # Changed from 'message_id' to 'id', 'sent_at' to 'timestamp'
    list_filter = ['is_read', 'timestamp', 'sender']  # Changed 'sent_at' to 'timestamp'
    search_fields = ['content', 'sender__username']
    list_editable = ['is_read']