

def f1_gametos(r):
    return {"AB":(1-r)/2 , "Ab":r/2 , "aB":r/2 , "ab":(1-r)/2 }

def calcular_gametos(clave,r):
    
    gametos = {}
    
    partes = clave.split("/")
    if len(partes)!=2: return{}
    
    p1, p2 = partes[0],partes[1]
    
    a1, b1 = p1[0], p1[1]
    a2, b2 = p2[0], p2[1]
    
    for p in [p1,p2,a1+b2,a2+b1]:
        gametos[p]=0
        
    #Parentales
    gametos[p1]+=(1-r)/2
    gametos[p2]+=(1-r)/2
    
    #Recombinantes
    gametos[a1+b2]+=r/2
    gametos[a2+b1]+=r/2

    return gametos

def fn(raw_genotipos,r):
    
    #Calcula los gametos de la generacion actual
    
    total ={}
    
    #vemos cada progenitor
    for clave,valor in raw_genotipos.items():
        
        #vemos los gametos del progenitor
        gametos = calcular_gametos(clave,r)
        
        #se cruzan entre si
        for c,v in gametos.items(): 
            for c1,v1 in gametos.items(): 
                
                cruce=v*v1
                frec_global = cruce*valor
                
                resultante= c+"/"+c1
                total[resultante]=total.get(resultante,0)+frec_global
        

    return total


def genotipos_fenotipos_show(raw_genotipos):
    genotipos = {}
    fenotipos={}
    
    for clave,valor in raw_genotipos.items():
       
       letras = clave.replace("/","")
       
       #Obtengo el genotipo, hago sorted (Ab/aB igual que AB/ab por ejemplo)
       genotipo ="".join(sorted(letras,key=lambda x:{"A":0,"a":1,"B":2,"b":3}[x]))
            
       #Sumo la frecuencia a la existente o a 0 si no está en el diccionario
       frecuencia = genotipos.get(genotipo,0)+valor
            
       #Los añado al diccionario que contiene las frecuencias de los genotipos
       genotipos[genotipo]=frecuencia
            
       
       #Separo cada letra para fijarme en la primera y la tercera
       
       alelos=list(genotipo)
       
       if alelos[0]=="A" and alelos[2]=="B":
            fenotipo="A-B-"
            
       elif alelos[0]=="A" and alelos[2]=="b":
            fenotipo="A-bb"
        
       elif alelos[0]=="a" and alelos[2]=="B":
            fenotipo="aaB-"
            
       else:
            fenotipo="aabb"
            
       frec = fenotipos.get(fenotipo,0)+valor
       fenotipos[fenotipo]=frec
       
    #limito el numero de digitos por cuesitones esteticas
    for c in genotipos:genotipos[c] = round(genotipos[c],6)
    for c in fenotipos: fenotipos[c] = round(fenotipos[c],6)

    
    #Mostrar en pantalla:
    print("FRECUENCIAS GENOTIPICAS\n")
    for clave, valor in genotipos.items():
         print(clave+": "+str(valor)+"\n")    
         
    #Mostrar en pantalla:
    print("FRECUENCIAS FENOTIPICAS\n")
    for clave,valor in fenotipos.items():
        print(clave+": "+str(valor)+"\n")
       
        
    #Devolver el diccionario
    return fenotipos, genotipos


#No uso ninguna tilde para evitar problemas de lectura
def main():
        print("Bienvenido al programa que calcula las frecuencias fenotipicas y genotipicas\n")
        r= float(input("Dime la fraccion de recombinacion (debe estar entre 0 y 0.5)"))
        g= int(input("Dime el numero de generaciones"))
        
        
        #hago la f2 por separado porque es distinto su calculo al resto
        
        gametosF1 = f1_gametos(r)
        raw_f2={}
        for c,v in gametosF1.items():
            for c1,v1 in gametosF1.items():
                raw_f2[c+"/"+c1]=raw_f2.get(c+"/"+c1,0)+(v*v1)
    
        fen2,gen2 = genotipos_fenotipos_show(raw_f2)
        
        act = raw_f2
        for i in range(3,g+1):
            
            print("GENERACION: "+str(i))
            
            act=fn(act,r)
            fen,gen = genotipos_fenotipos_show(act)
        
        input("Pulsa enter para terminar")
            
if __name__ == "__main__":
    main()