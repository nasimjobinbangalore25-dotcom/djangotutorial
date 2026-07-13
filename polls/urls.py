'''

from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),



]

'''



from django.contrib import admin
from django.urls import path
from polls import views  # Import your application views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='polls'),  # Maps the root URL (homepage) to your view
]



'''

from django.urls import path
from . import views

urlpatterns = [
    # Leaving the string empty means this handles the root home address
    path('', views.home_view, name='home'),
]
'''