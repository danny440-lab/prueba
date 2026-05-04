#calculadora de masa corporal

print("Nombre del paciente: ")
nombre = input()
print("Peso del paciente (kg): ")
peso = float(input())
print("Altura del paciente (m): ")
altura = float(input())
imc = peso / (altura ** 2)
if imc < 18.5:
    print("Bajo peso")
elif 18.5 <= imc < 24.9:
    print("Peso normal")    
elif 25 <= imc < 29.9:
    print("Sobrepeso")
else:
    print("Obesidad")

print("IMC del paciente", nombre, ":", round(imc, 2))     
