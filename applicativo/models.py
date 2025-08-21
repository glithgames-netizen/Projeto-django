from django.db import models

class Diretor (models.Model):
    nome = models.TextField(max_length=120)
    escola = models.ForeignKey("Escola", related_name="diretor", on_delete=models.CASCADE)
          
    def __str__(self):
        return self.nome  

class Aluno (models.Model):
    nome = models.TextField(max_length=120)
    escola = models.ManyToManyField("Escola", related_name="alunos")
    
    def __str__(self):
        return self.nome  
    
class Professor (models.Model):
    nome = models.TextField(max_length=120)
    escola = models.ForeignKey("Escola", related_name="professor", on_delete=models.CASCADE)
    
    def __str__(self):
        return self.nome 
     
class Turma (models.Model):
    nome = models.TextField(max_length=120)
    professor = models.ForeignKey(Professor, related_name="turma", on_delete=models.CASCADE)
    alunos = models.ManyToManyField(Aluno, related_name= "turma")
    
    def __str__(self):
        return self.nome  
    
class Escola (models.Model):
    nome = models.TextField(max_length=120)
    
    def __str__(self):
        return self.nome