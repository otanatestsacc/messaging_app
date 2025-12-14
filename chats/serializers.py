from rest_framework import serializers
from .models import Conversation, Message
from users.serializers import UserSerializer

class ConversationSerializer(serializers.ModelSerializer):
    participants = UserSerializer(many=True, read_only=True)
    
    class Meta:
        model = Conversation
        fields = ['id', 'participants', 'created_at', 'updated_at']

class MessageSerializer(serializers.ModelSerializer):
    sender = UserSerializer(read_only=True)
    # This field is declared here...
    conversation_id = serializers.PrimaryKeyRelatedField(
        queryset=Conversation.objects.all(), 
        source='conversation',
        write_only=True
    )
    
    class Meta:
        model = Message
        # ...so it MUST be included in this fields list
        fields = ['id', 'conversation', 'conversation_id', 'sender', 'content', 'timestamp', 'is_read']
        read_only_fields = ['id', 'timestamp', 'sender', 'conversation']   