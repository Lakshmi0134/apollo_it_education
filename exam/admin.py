from django.contrib import admin
from .models import Question, Result
from .models import Institution
from .models import StudentRegistration

admin.site.register(StudentRegistration)

admin.site.register(Institution)
admin.site.register(Question)
admin.site.register(Result)