"""
URL configuration for gid project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.i18n import i18n_patterns
from common.views import sincronizar_view

urlpatterns = [
    path('admin/sincronizar/', sincronizar_view, name='sincronizar_dados'),
    path('admin/', admin.site.urls),
]

# Páginas do painel: em português sem prefixo (/pesquisa/) e em inglês com prefixo (/en/pesquisa/)
urlpatterns += i18n_patterns(
    path('', include('common.urls')), # Verifique se esta linha existe
    path('', include('homepage.urls', namespace='homepage')),
    path('pessoal/', include('sucupira.urls', namespace='pessoal')),
    path('posgrad/', include('sucupira.urls', namespace='posgrad')),
    path('graficos/', include('baseGraficos.urls')),
    path('pesquisa/', include('openalex.urls', namespace='openalex')),
    path('rankings/', include('rankings.urls', namespace='rankings')),
    prefix_default_language=False,
)
