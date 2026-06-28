from django.urls import path
from . import views

urlpatterns = [

    # Admin / Warden
    path('timetable/', views.manage_timetable, name='manage_timetable'),
    path('issue-token/', views.issue_token, name='issue_token'),
    path('view-tokens/', views.view_tokens, name='view_tokens'),
    path('mark-used/<int:token_id>/', views.mark_token_used, name='mark_token_used'),
    path('cancel/<int:token_id>/', views.cancel_token, name='cancel_token'),

    # Student
    path('student/timetable/', views.student_timetable, name='student_timetable'),
    path('student/tokens/', views.student_tokens, name='student_tokens'),

]