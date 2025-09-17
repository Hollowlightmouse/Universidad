# P = True
# Q = False
# Implica = (not P) or Q
# print("P implica Q es:", Implica)

# # Convierte la entrada del usuario a booleano usando lower() y comparación
# P = input("Ingrese el valor de P (True/False): ")
# Q = input("Ingrese el valor de Q (True/False): ")
# P = P.strip().lower() == "true"  #Quita espacios y convierte a minúsculas
# Q = Q.strip().lower() == "true"
# Implica = (not P) or Q

# print(f"si P es {P} y Q es {Q} entonces implica {Implica}")

# P = input("Ingrese el valor de P (True/False): ")
# Q = input("Ingrese el valor de Q (True/False): ")
# P = P.strip().lower() == "true"#Quita espacios y convierte a minúsculas
# Q = Q.strip().lower() == "true" 
# Implica = (not P) and Q
# print(f"si P es {P} y Q es {Q} entonces implica {Implica}")
# Solicita al usuario ingresar 1 (True) o 0 (False) y convierte la entrada a booleano usando int()
P = bool(int(input("Ingrese el valor de P (1: True / 0: False): ")))
Q = bool(int(input("Ingrese el valor de Q (1: True / 0: False): ")))
Implica = (not P) and Q
print(f"si P es {P} y Q es {Q} entonces implica {Implica}")
