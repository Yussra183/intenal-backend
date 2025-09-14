





# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import (
#     UserViewSet,
#     ProposalViewSet,
#     NotificationViewSet,
#     AssignmentViewSet,
#     DocumentViewSet,
#     TemplateViewSet,
#     TemplateViewRecordViewSet,
#     login_api,
#     logout_api,
#     unread_notifications,
#     pending_assignments,
 
# )
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .models import Template
# from .views import dashboard_stats

# # --- Router ---
# router = DefaultRouter()
# router.register(r'users', UserViewSet, basename='user')
# router.register(r'proposals', ProposalViewSet, basename='proposal')
# router.register(r'notifications', NotificationViewSet, basename='notification')
# router.register(r'assignments', AssignmentViewSet, basename='assignment')
# router.register(r'documents', DocumentViewSet, basename='document')
# router.register(r'templates', TemplateViewSet, basename='template')            # templates CRUD
# router.register(r'template-views', TemplateViewRecordViewSet, basename='template-view')  # record views

# # --- Optional endpoint for just clickable links ---
# @api_view(['GET'])
# def template_links(request):
#     templates = Template.objects.all()
#     data = [{"name": t.name, "url": t.url} for t in templates]
#     return Response(data)

# # --- URL patterns ---
# urlpatterns = [
#     path('api/', include(router.urls)),

#     # Auth
#     path('api/login/', login_api, name='api-login'),
#     path('api/logout/', logout_api, name='api-logout'),

#     # Custom endpoints
#     path('api/notifications/unread/', unread_notifications, name='unread-notifications'),
#     path('api/assignments/pending/', pending_assignments, name='pending-assignments'),

#     # Proposal custom actions
#     path('api/proposals/<int:pk>/upload_proposal/', ProposalViewSet.as_view({'post': 'upload_proposal'}), name='proposal-upload-proposal'),
#     path('api/proposals/<int:pk>/upload_final/', ProposalViewSet.as_view({'post': 'upload_final'}), name='proposal-upload-final'),
#     path('api/proposals/<int:pk>/documents/', ProposalViewSet.as_view({'get': 'documents'}), name='proposal-documents'),

#     # Document custom action
#     path('api/documents/upload_general/', DocumentViewSet.as_view({'post': 'upload_general'}), name='document-upload-general'),

#     # Templates clickable links
#     path('api/templates/links/', template_links, name='template-links'),


#   path('api/dashboard/stats/', dashboard_stats, name='dashboard-stats'),

# ]


















# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from rest_framework.decorators import api_view
# from rest_framework.response import Response

# from .views import (
#     UserViewSet,
#     ProposalViewSet,
#     NotificationViewSet,
#     AssignmentViewSet,
#     DocumentViewSet,
#     TemplateViewSet,
#     TemplateViewRecordViewSet,
#     login_api,
#     logout_api,
#     unread_notifications,
#     pending_assignments,
#     dashboard_stats,
# )
# from .models import Template

# # ----------------------------
# # Router za CRUD
# # ----------------------------
# router = DefaultRouter()
# router.register(r'users', UserViewSet, basename='user')
# router.register(r'proposals', ProposalViewSet, basename='proposal')
# router.register(r'notifications', NotificationViewSet, basename='notification')
# router.register(r'assignments', AssignmentViewSet, basename='assignment')
# router.register(r'documents', DocumentViewSet, basename='document')
# router.register(r'templates', TemplateViewSet, basename='template')
# router.register(r'template-views', TemplateViewRecordViewSet, basename='template-view')


# # ----------------------------
# # Custom endpoint kwa clickable template links
# # ----------------------------
# @api_view(['GET'])
# def template_links(request):
#     templates = Template.objects.all()
#     data = [{"name": t.name, "url": t.url} for t in templates]
#     return Response(data)


# # ----------------------------
# # URL Patterns
# # ----------------------------
# urlpatterns = [
#     # Router APIs
#     path('api/', include(router.urls)),

#     # Auth
#     path('api/login/', login_api, name='api-login'),
#     path('api/logout/', logout_api, name='api-logout'),

#     # Custom endpoints
#     path('api/notifications/unread/', unread_notifications, name='unread-notifications'),
#     path('api/assignments/pending/', pending_assignments, name='pending-assignments'),
#     path('api/templates/links/', template_links, name='template-links'),
#     path('api/dashboard/stats/', dashboard_stats, name='dashboard-stats'),

#     # Proposal Custom Actions
#     path(
#         'api/proposals/<int:pk>/upload_proposal/',
#         ProposalViewSet.as_view({'post': 'upload_proposal'}),
#         name='proposal-upload-proposal'
#     ),
#     path(
#         'api/proposals/<int:pk>/upload_final/',
#         ProposalViewSet.as_view({'post': 'upload_final'}),
#         name='proposal-upload-final'
#     ),
#     path(
#         'api/proposals/<int:pk>/documents/',
#         ProposalViewSet.as_view({'get': 'documents'}),
#         name='proposal-documents'
#     ),

#     # Document Custom Action
#     path(
#         'api/documents/upload_general/',
#         DocumentViewSet.as_view({'post': 'upload_general'}),
#         name='document-upload-general'
#     ),
# ]






















from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .views import (
    UserViewSet,
    ProposalViewSet,
    NotificationViewSet,
    AssignmentViewSet,
    DocumentViewSet,
    TemplateViewSet,
    TemplateViewRecordViewSet,
    login_api,
    logout_api,
    unread_notifications,
    pending_assignments,
    dashboard_stats,
)
from .models import Template

# ----------------------------
# Router za CRUD
# ----------------------------
router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'proposals', ProposalViewSet, basename='proposal')
router.register(r'notifications', NotificationViewSet, basename='notification')
router.register(r'assignments', AssignmentViewSet, basename='assignment')
router.register(r'documents', DocumentViewSet, basename='document')
router.register(r'templates', TemplateViewSet, basename='template')
router.register(r'template-views', TemplateViewRecordViewSet, basename='template-view')

# ----------------------------
# Custom endpoint kwa clickable template links
# ----------------------------
@api_view(['GET'])
def template_links(request):
    templates = Template.objects.all()
    data = [{"name": t.name, "url": t.url} for t in templates]
    return Response(data)

# ----------------------------
# URL Patterns
# ----------------------------
urlpatterns = [
    # Router APIs
    path('api/', include(router.urls)),

    # Auth
    path('api/login/', login_api, name='api-login'),
    path('api/logout/', logout_api, name='api-logout'),

    # Custom endpoints
    path('api/notifications/unread/', unread_notifications, name='unread-notifications'),
    path('api/assignments/pending/', pending_assignments, name='pending-assignments'),
    path('api/templates/links/', template_links, name='template-links'),
    path('api/dashboard/stats/', dashboard_stats, name='dashboard-stats'),

    # Proposal Custom Actions
    path(
        'api/proposals/<int:pk>/upload_proposal/',
        ProposalViewSet.as_view({'post': 'upload_proposal'}),
        name='proposal-upload-proposal'
    ),
    path(
        'api/proposals/<int:pk>/upload_final/',
        ProposalViewSet.as_view({'post': 'upload_final'}),
        name='proposal-upload-final'
    ),
    path(
        'api/proposals/<int:pk>/approve/',
        ProposalViewSet.as_view({'post': 'approve'}),
        name='proposal-approve'
    ),
    path(
        'api/proposals/<int:pk>/documents/',
        ProposalViewSet.as_view({'get': 'documents'}),
        name='proposal-documents'
    ),
    # APIs kwa SubmitResearch component
    path(
        'api/proposals/available/',
        ProposalViewSet.as_view({'get': 'available'}),
        name='proposal-available'
    ),
    path(
        'api/proposals/my_researches/',
        ProposalViewSet.as_view({'get': 'my_researches'}),
        name='proposal-my-researches'
    ),
    path(
        'api/proposals/<int:pk>/submit_available/',
        ProposalViewSet.as_view({'post': 'submit_available'}),
        name='proposal-submit-available'
    ),

    # Document Custom Action
    path(
        'api/documents/upload_general/',
        DocumentViewSet.as_view({'post': 'upload_general'}),
        name='document-upload-general'
    ),
]
