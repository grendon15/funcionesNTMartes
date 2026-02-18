#Crear una lista de 200 notas
#En python se usan librerias para facilitar ser como ELBRO
import random

numeroAleatorio=random.randint(1,5)
print(f"el numero generado fue: {numeroAleatorio}")

notas=[]
for  i in range (5):
    nota=random.randint(1,5)
    #como agrego un elemento a una lista
    notas.append(nota)
print(notas)

#probando los metodos de las listas(list methods)
notas.insert(0,45)
#remove, elimina el numero que uno va a buscar mas no el indice
#pop elimina el indice
#notas.remove(1)
#notas.pop(0)
#el sort organiza de menos a mayor y el sort(reverse=True) es de mayor a menor
#notas.sort(reverse=True)
# la funcion index, indica el indice donde esta el valor 
#valor=notas.index(45)
#el clear se utilzia para borrar todos los datos
notas.clear()
print(notas)

