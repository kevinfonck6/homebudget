from django.contrib import admin

from .models import Household
from .models import HouseholdMember


admin.site.register(Household)
admin.site.register(HouseholdMember)