from django.urls import path
from . import views

urlpatterns = [
    # Submit the exam for a specific course
    path('submit/<int:course_id>/', views.submit_exam, name='submit_exam'),

    # Display and evaluate the exam result
    path('result/<int:submission_id>/', views.show_exam_result, name='exam_result'),
]
