from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from appdata.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('firSave/', firSave),
    path('firView/', firView),
    path('firDelete/<int:id>', firDelete),
    path('login/', login),
    path('', index1),
    path('checkCrime/', checkCrime),
    path('policelogin/', policelogin),
    path('policecheckCrime/', policecheckCrime),
    path('policeRegister/', policeRegister),
    path('firSave/', firSave),
    path('firSave/', firSave),
    
    
]
if settings.DEBUG:
        urlpatterns+= static(settings.MEDIA_URL,
                              document_root=settings.MEDIA_ROOT)