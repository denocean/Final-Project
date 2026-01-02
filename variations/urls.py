from django.urls import path
from . import views

urlpatterns = [
    path('', views.VariationListView.as_view(), name='variation-list'),
    path('create/', views.VariationCreateView.as_view(), name='variation-create'),
    path('<int:pk>/', views.VariationDetailView.as_view(), name='variation-detail'),
    path('<int:pk>/update/', views.VariationUpdateView.as_view(), name='variation-update'),
    path('<int:pk>/delete/', views.VariationDeleteView.as_view(), name='variation-delete'),
]
