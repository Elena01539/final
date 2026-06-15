comentario=str(input("Ingresa un comentario positivo: ")).strip().lower()
cont=0
while cont==0:
        for palabra in comentario:
                if palabra=="malo":
                       print("mal comentario,intente de nuevo")
                       comentario=str(input("Ingresa un comentario positivo: ")).strip().lower()
                else:
                       print("exito")
                       cont=1

    
        
