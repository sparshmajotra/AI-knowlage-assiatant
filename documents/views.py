from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .serializers import DocumentUploadSerializer
from .models import DocumentChunk
from .utils.pdf_extractor import extract_text_from_pdf
from .utils.chunker import chunk_text
from .ai.indexer import index_chunks  
from .ai.embeddings import embed_text
from .ai.vector_store import load_index
from .ai.cleaner import clean_chunks
from .ai.summarizer import summarize_text
from .models import ChatSession, ChatMessage
from rest_framework.generics import ListAPIView
from .serializers import ChatMessageSerializer
import numpy as np

class DocumentUploadView(APIView):
    permission_classes = []

    def post(self, request):
        serializer = DocumentUploadSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():
            document = serializer.save()

            # 1️⃣ Extract text from PDF
            text = extract_text_from_pdf(document.file.path)

            # 2️⃣ Chunk the text
            chunks = chunk_text(text)

            # 3️⃣ Save chunks to database
            for chunk in chunks:
                DocumentChunk.objects.create(
                    document=document,
                    content=chunk["content"],
                    chunk_index=chunk["index"]
                )

            # ✅ 4️⃣ FETCH SAVED CHUNKS
            document_chunks = DocumentChunk.objects.filter(document=document)

            # ✅ 5️⃣ INDEX CHUNKS INTO AI / VECTOR DB
            index_chunks(document_chunks)

            # 6️⃣ Return response
            return Response(
                {"message": "PDF uploaded, processed, and indexed successfully"},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AskQuestionView(APIView):
    permission_classes = []

    def post(self, request):
        question = request.data.get("question")

        if not question:
            return Response(
                {"error": "Question is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        # 🔹 0️⃣ CREATE OR REUSE CHAT SESSION
        session, _ = ChatSession.objects.get_or_create(
            user=request.user
        )

        # 1️⃣ Embed question
        query_vector = embed_text(question)
        query_vector = np.array([query_vector]).astype("float32")

        # 2️⃣ Search FAISS
        index = load_index()
        D, I = index.search(query_vector, k=3)

        # 3️⃣ Fetch chunks + sources
        chunks = list(DocumentChunk.objects.select_related("document"))
        raw_chunks = []
        sources = set()

        for idx in I[0]:
            if idx < len(chunks):
                raw_chunks.append(chunks[idx].content)
                sources.add(chunks[idx].document.filename)

        # 4️⃣ Clean + summarize
        merged_answer = clean_chunks(raw_chunks)
        final_answer = summarize_text(merged_answer)

        # 🔹 5️⃣ SAVE CHAT MESSAGE
        ChatMessage.objects.create(
            session=session,
            question=question,
            answer=final_answer,
            sources=list(sources)
        )

        # 6️⃣ Return response
        return Response(
            {
                "question": question,
                "answer": final_answer,
                "sources": list(sources)
            },
            status=status.HTTP_200_OK
        )


class ChatHistoryView(ListAPIView):
    permission_classes = []
    serializer_class = ChatMessageSerializer

    def get_queryset(self):
        return ChatMessage.objects.filter(
            session__user=self.request.user
        ).order_by("-created_at")