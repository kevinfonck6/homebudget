from django.db import models

from common.models import BaseModel
from users.models import User


class Household(BaseModel):

    name = models.CharField(
        max_length=150
    )

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='owned_households'
    )


    def __str__(self):

        return self.name

class HouseholdMember(BaseModel):

    ROLE_CHOICES = [

        ('owner', 'Owner'),
        ('admin', 'Admin'),
        ('member', 'Member')

    ]


    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name='household_memberships'
    )


    household = models.ForeignKey(

        Household,

        on_delete=models.CASCADE,

        related_name='members'
    )


    role = models.CharField(

        max_length=20,

        choices=ROLE_CHOICES,

        default='member'
    )


    def __str__(self):

        return f'{self.user.email} - {self.role}'