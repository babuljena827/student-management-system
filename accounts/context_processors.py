from django.conf import settings

def college_name(request):
    return {'college_name': settings.COLLEGE_NAME}