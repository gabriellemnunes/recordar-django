from django.urls import include, path
from . import views
from .views_anamnese import anamnese

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('consultas/', views.consultas, name='consultas'),
    path('consultas/<int:pk>/cancelar/', views.cancelar_consulta, name='cancelar_consulta'),
    path('medicamentos/', include('recordar.urls_medicamentos')),
    path('anamnese/', anamnese, name='anamnese'),
    path('pacientes/', views.pacientes, name='pacientes'),
    path('pacientes/<int:pk>/editar/', views.editar_paciente, name='editar_paciente'),
    path('pacientes/<int:pk>/excluir/', views.excluir_paciente, name='excluir_paciente'),
]
