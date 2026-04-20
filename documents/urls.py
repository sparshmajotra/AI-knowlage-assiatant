from django.urls import path
from .views import DocumentUploadView
from .views import DocumentUploadView, AskQuestionView, ChatHistoryView

urlpatterns = [
    path('upload/', DocumentUploadView.as_view(), name='document-upload'),
    path('ask/', AskQuestionView.as_view()),
    path('history/', ChatHistoryView.as_view()),

]
