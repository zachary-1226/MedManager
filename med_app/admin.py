from django.contrib import admin
from med_app.models import Patient , Consulation , Rv , Ordonance , Certificat
# Register your models here.

admin.site.register(Patient)
admin.site.register(Consulation)
admin.site.register(Rv)
admin.site.register(Ordonance)
admin.site.register(Certificat)
