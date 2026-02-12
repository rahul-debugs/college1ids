# from django.urls import path
# from . import views

# urlpatterns = [
#     # Camera System
#     path('camera/', views.camera_page, name='camera'),
#     path('verify/', views.verify, name='verify'),
#     path('real/', views.real_camera, name='real_camera'),

#     # Dashboard (logs page)
#     path('', views.dashboard, name='dashboard'),

#     # ML Metrics Page
   
#     path('metrics/', views.metrics_view, name='metrics'),

# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('camera/', views.camera_page, name='camera'),
    path('verify/', views.verify, name='verify'),
    path('real/', views.real_camera, name='real_camera'),
    path('metrics/', views.metrics_view, name='metrics'),
    path('clear/', views.clear_logs, name='clear_logs'),  # ✅ new
]
