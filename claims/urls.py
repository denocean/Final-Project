from django.urls import path
from . import views

urlpatterns = [
    path('', views.ClaimListView.as_view(), name='claim-list'),
    path('create/', views.ClaimCreateView.as_view(), name='claim-create'),
    path('<int:pk>/', views.ClaimDetailView.as_view(), name='claim-detail'),
    path('<int:pk>/update/', views.ClaimUpdateView.as_view(), name='claim-update'),
    path('<int:pk>/delete/', views.ClaimDeleteView.as_view(), name='claim-delete'),
]
