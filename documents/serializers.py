from rest_framework import serializers
from .models import Document
from rest_framework import serializers
from .models import ChatMessage




class DocumentUploadSerializer(serializers.ModelSerializer):
    filename = serializers.CharField(read_only=True)

    class Meta:
        model = Document
        fields = ('id', 'file', 'filename')

    def create(self, validated_data):
        request = self.context['request']
        validated_data['user'] = request.user
        validated_data['filename'] = validated_data['file'].name
        return super().create(validated_data)


class QuestionSerializer(serializers.Serializer):
    question = serializers.CharField()


class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ("id", "question", "answer", "sources", "created_at")