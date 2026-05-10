from med_app import views
from django.urls import re_path 


urlpatterns = [
    re_path(r'^$',views.indexview.as_view(),name='index'),
    
    re_path(r'^dashboard/$',views.dashboard.as_view(),name='tableau du bord'),
    re_path(r'^patient-autocomp/$', views.PatientAutocomp.as_view(), name='patient-autocomp'),
    re_path(r'^patient/$',views.patientlist.as_view(),name='patient'),
    re_path(r'^pateint_detail/(?P<pk>\d+)/$',views.pateintdetail.as_view(),name='patient detail'),
    re_path(r'^patient/new/$',views.create_patient.as_view(),name='new patient'),
    re_path(r'^patient/(?P<pk>\d+)/edit/$',views.update_patient.as_view(),name='edit patient'),
    re_path(r'^patient/(?P<pk>\d+)/remove/$',views.patient_remove,name='remove_patient'),
    ##########################################################################################
    re_path(r'^consultation/$',views.consultationlist.as_view(),name='consultation'),
    re_path(r'^consultation_detail/(?P<pk>\d+)/$',views.consultationdetail.as_view(),name='consultation detail'),
    re_path(r'^consultation/new/$',views.create_consultation.as_view(),name='new consultation'),
    re_path(r'^consultation/(?P<pk>\d+)/edit/$',views.update_consultation.as_view(),name='edit consultation'),
    re_path(r'^consultation/(?P<pk>\d+)/remove/$',views.consultation_remove,name='remove_consultation'),
    ##########################################################################################
    re_path(r'^ordonance/$',views.ordonancelist.as_view(),name='ordonance'),
    re_path(r'^ordonance_detail/(?P<pk>\d+)/$',views.ordonancedetail.as_view(),name='ordonance detail'),
    re_path(r'^ordonance/new/$',views.create_ordonance.as_view(),name='new ordonance'),
    re_path(r'^ordonance/(?P<pk>\d+)/edit/$',views.update_ordonance.as_view(),name='edit ordonance'),
    re_path(r'^ordonance/(?P<pk>\d+)/remove/$',views.ordonance_remove,name='remove_ordonance'),
    ############################################################################################
    re_path(r'^certificat/$',views.certificatlist.as_view(),name='certificat'),
    re_path(r'^certificat_detail/(?P<pk>\d+)/$',views.certificatdetail.as_view(),name='certificat detail'),
    re_path(r'^certificat/new/$',views.create_certificat.as_view(),name='new certificat'),
    re_path(r'^certificat/(?P<pk>\d+)/edit/$',views.update_certificat.as_view(),name='edit certificat'),
    re_path(r'^certificat/(?P<pk>\d+)/remove/$',views.certificat_remove,name='remove_certificat'),
    ############################################################################################
    re_path(r'^rv/$',views.rvlist.as_view(),name='rv'),
    re_path(r'^rv_detail/(?P<pk>\d+)/$',views.rvdetail.as_view(),name='rv detail'),
    re_path(r'^rv/new/$',views.create_rv.as_view(),name='new rv'),
    re_path(r'^rv/(?P<pk>\d+)/edit/$',views.update_rv.as_view(),name='edit rv'),
    re_path(r'^rv/(?P<pk>\d+)/remove/$',views.rv_remove,name='remove_rv'),




]
