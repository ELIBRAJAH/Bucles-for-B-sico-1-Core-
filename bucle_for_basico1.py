#1)imprime todos los números enteros del 0 al 100
#for numero in range(101):
    #print(numero)





#2)Múltiples de 2: imprime todos los números múltiplos de 2 entre 2 y 500
#for number in range(2, 501, 2):
    #print(number)



#3)imprime los números enteros del 1 al 100. Si es divisible por 5 imprime “ice ice” en vez del número. Si es divisible por 10, imprime “baby”
#for n in range(1, 101):
    #if n % 10 == 0:
        #print("baby")
    #elif n % 5 == 0:
        #print("ice ice")
    #else:
        #print(n)  


#4) suma los números pares del 0 al 500,000 e imprime la suma total.
total = 0
#for nm in range(0, 500001, 2):
    #total += nm

#print(total)  


#5) imprime los números positivos comenzando desde 2024, en cuenta regresiva de 3 en 3  
#for v in range(2024, 0, -3):
    #print(v)   


#6)establece tres variables: numInicial, numFinal y multiplo. Comenzando en numInicial y pasando por numFinal, imprime los números enteros que sean múltiplos de multiplo. Por ejemplo: si numInicial = 10, numFinal = 150, y multiplo = 5    
numInicial = 10
numFinal = 150
multiplo = 5

#for i in range(numInicial, numFinal + 1):
    #if i % multiplo == 0:
        #print(i)