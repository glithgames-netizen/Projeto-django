from django.contrib import admin
from applicativo.models import Aluno,Turma,Escola,Diretor,Professor
# Register your models here.
admin.site.register([Aluno,Turma,Escola,Diretor,Professor])