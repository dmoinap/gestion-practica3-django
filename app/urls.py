from django.conf import settings
from django.contrib import admin
from django.urls import path, include
from django.views.decorators.csrf import csrf_exempt
from graphene_django.views import GraphQLView
from app.schema import schema
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('admin/', admin.site.urls),
]

if settings.HABILITAR_GRAPHQL:
    urlpatterns.append(
        path("graphql/", csrf_exempt(
            GraphQLView.as_view(graphiql=True, schema=schema)
        ))
    )

if settings.HABILITAR_MENSAJES:
    urlpatterns.append(
        path('api/mensajes/', include('mensajes.urls'))
    )
