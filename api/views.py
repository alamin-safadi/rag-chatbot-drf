from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import ChatSerializer
from .rag.pipeline import rag_answer

class ChatAPIView(APIView):
    def post(self, request):
        serializer = ChatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        answer, sources = rag_answer(serializer.validated_data["question"])

        return Response({
            "answer": answer,
            "sources": sources
        })
