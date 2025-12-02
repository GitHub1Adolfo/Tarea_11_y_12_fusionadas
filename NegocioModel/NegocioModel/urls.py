"""
URL configuration for NegocioModel project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
"""
URL configuration for NegocioModel project.
Versión fusionada con ambas implementaciones de API
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from tiendaApp import views as vistas
from tiendaApi import views as vistasApi

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Rutas de la aplicación web tradicional (tarea 11)
    path('', vistas.inicio, name='inicio'),
    path('empleadoAdd/', vistas.crear_empleado, name='crearEmpleados'),
    path('empleadoEdit/<int:empleado_id>/', vistas.cargar_editar_empleado, name='editarEmpleado'),
    path('empleadoEditado/<int:empleado_id>/', vistas.editar_empleado, name='empleadoEditado'),
    path('empleadoDel/<int:empleado_id>/', vistas.eliminar_empleado, name='eliminarEmpleado'),
    
    # Autenticación
    path('accounts/', include('django.contrib.auth.urls')),
    
    # API Simple con JsonResponse (tarea 11)
    path('empleadosApi/', vistasApi.empleadosApi, name='empleadosApi'),
    
    # API RESTful con Django REST Framework (tarea 12)
    path('api/empleados/', vistas.empleado_listado, name='empleado_listado'),
    path('api/empleados/<int:pk>/', vistas.empleado_detalle, name='empleado_detalle'),
    
    # Rutas alternativas para compatibilidad
    path('empleadosListApi/', vistas.empleado_listado, name='empleadoListaApi'),
    path('empleadosListApi/<int:pk>/', vistas.empleado_detalle, name='empleadoDetallaApi'),
    
]

# Configuración para servir archivos media y static en desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)