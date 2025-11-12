import whisper
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.views.generic import TemplateView
from .models import Transcription
from .serializers import TranscriptionSerializer

model = whisper.load_model("base")  # You can use "tiny", "small", "medium", "large"

class TranscribeView(APIView):
    def post(self, request, *args, **kwargs):
        file = request.FILES.get("file")
        if not file:
            return Response({"error": "No file uploaded"}, status=status.HTTP_400_BAD_REQUEST)

        transcription = Transcription.objects.create(file=file)

        # Save file locally
        file_path = transcription.file.path

        # Run Whisper
        result = model.transcribe(file_path)
        transcription.transcript = result["text"]
        transcription.save()

        serializer = TranscriptionSerializer(transcription)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class HomeView(TemplateView):
    template_name = "transcription/index.html"


class LoginView(TemplateView):
    template_name = "transcription/login.html"


class CreateAccountView(TemplateView):
    template_name = "transcription/createAccount.html"


class AdminView(TemplateView):
    template_name = "transcription/admin.html"
