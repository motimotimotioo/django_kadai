from django.contrib import admin
from .models import Equipment, Category, Loan


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
       list_display = ("name", "category", "location", "status")


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ("equipment", "borrower", "borrowed_at", "due_date", "returned_at")