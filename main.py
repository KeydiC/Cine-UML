from models import *

print("--- Usuarios refistrados ---")
u1=Usuario(1,"Jax","jax@gmail.com","3535",100)
u2=Usuario(2,"Pomni","pompom@gmail.com","36546",50)
u3=Usuario(3,"Ragatha","ragaa@gmail.com","65765",75)
u4=Usuario(4,"Zooble","zooble@gmail.com","45677",125)
u5=Usuario(5,"Gangle","loveanime@gmail.com","87568",20)
u6=Usuario(6,"Kinger","kinger@gmail.com","5346",150)
u7=Usuario(7,"Majo","majitoo@gmail.com","734667",10)
u8=Usuario(8,"Rafa","rafaelf@gmail.com","823418",75)
u9=Usuario(9,"Osvaldo","osvaldof@gmail.com","75348",5)
u10=Usuario(10,"Andree","andreelet@gmail.com","928485",0)
print(u1.nombre, u1.email,u1.telefono, u1.puntosFidelidad)
print(u2.nombre, u2.email,u2.telefono, u2.puntosFidelidad)
print(u3.nombre, u3.email,u3.telefono, u3.puntosFidelidad)
print(u4.nombre, u4.email,u4.telefono, u4.puntosFidelidad)
print(u5.nombre, u5.email,u5.telefono, u5.puntosFidelidad)
print(u6.nombre, u6.email,u6.telefono, u6.puntosFidelidad)
print(u7.nombre, u7.email,u7.telefono, u7.puntosFidelidad)
print(u8.nombre, u8.email,u8.telefono, u8.puntosFidelidad)
print(u9.nombre, u9.email,u9.telefono, u9.puntosFidelidad)
print(u10.nombre, u10.email,u10.telefono, u10.puntosFidelidad)

print("\n--- CARTELERA ---")
p1=Pelicula("Zootopia 2",105,"A","Animacion")
p2=Pelicula("Kimetsu no yaiba",100,"B","Animacion")
p3=Pelicula("Lejos de ti",180,"A","Drama")
p4=Pelicula("Spiderman",130,"B","Accion")
p5=Pelicula("Avengers",190,"B","Accion")
p6=Pelicula("GHOST",70,"C","Terror")
p7=Pelicula("rOBOTS",30,"A","Animacion")
p8=Pelicula("Glowbert",110,"A","Animacion")
p9=Pelicula("Viaje de Chihiro",65,"A","Animacion")
p10=Pelicula("Castillo vagabundo",88,"A","Animacion")
print(p1.titulo, p1.duracion,p1.clasificacion,p1.genero)
print(p2.titulo, p2.duracion,p2.clasificacion,p2.genero)
print(p3.titulo, p3.duracion,p3.clasificacion,p3.genero)
print(p4.titulo, p4.duracion,p4.clasificacion,p4.genero)
print(p5.titulo, p5.duracion,p5.clasificacion,p5.genero)
print(p6.titulo, p6.duracion,p6.clasificacion,p6.genero)
print(p7.titulo, p7.duracion,p7.clasificacion,p7.genero)
print(p8.titulo, p8.duracion,p8.clasificacion,p8.genero)
print(p9.titulo, p9.duracion,p9.clasificacion,p9.genero)
print(p10.titulo, p10.duracion,p10.clasificacion,p10.genero)


inventario=[
    Producto(1,"Palomitas",85,10),
    Producto(2,"Refresco",45,10),
    Producto(3,"Nachos",70,10),
    Producto(4,"HotDog",60,10),
    Producto(5,"Chocolates",35,10),
    Producto(6,"Agua",30,10),
    Producto(7,"Gomitas",25,10),
    Producto(8,"Pizza",90,10),
    Producto(9,"Crepa",55,10),
    Producto(10,"Combo1",250,10)
]
zona=ZonaComida(1,"Dulceria nwn",inventario)

ocupadoss=["A2"]
salaa=Sala(4,"04","IMAX",100,ocupadoss)
usr=Usuario(1188,"Catnap","catnap@gmail.com","555",100)
func=Funcion(101,p1,salaa,"16:00",150)

reserva=True
while reserva:
    print("\n"+"="*30)
    print("CINE")
    print("="*30)
    usr.login()
    res=Reserva(707,usr,func)
    exito=False
    while exito==False:
        print("\nOcupados:",salaa.ocupados)
        txt=input("Elige tus asientos (A1,A3 etc): ")
        listaa=txt.split(",")
        if res.verificar_asientos(listaa):
            exito=True
            print("[SISTEMA]: Boletos apartados ")
        else:
            print("[SISTEMA]: Elige asientos disponibles")

    print("\n--- MENU DULCERIA ---")
    print(inventario[0].detalle())
    print(inventario[1].detalle())
    print(inventario[2].detalle())
    print(inventario[3].detalle())
    print(inventario[4].detalle())
    print(inventario[5].detalle())
    print(inventario[6].detalle())
    print(inventario[7].detalle())
    print(inventario[8].detalle())
    print(inventario[9].detalle())

    comprando=True
    while comprando:
        opc_comida=input("\nQuieres comprar algo d comer?  (pon el ID o 'n'para no comprar nada): ")
        if opc_comida=="n" or opc_comida=="N":
            comprando=False
        else:
            num_prod=int(opc_comida)
            precio_p=zona.vender_por_id(num_prod)
            if precio_p>0:
                res.comidaTotal=res.comidaTotal+precio_p
                print(">> Listo, subtotal comida: $",res.comidaTotal)
            else:
                print(">> ERROR: No hay stock o el ID esta mal")
        
        if comprando:
            seguir=input("quieres comprar algo mas? (s/n): ")
            if seguir=="n" or seguir=="N":
                comprando=False

    opc_p=input("\nTienes codigo promocinal?(s/n): ")
    ahorro=0
    if opc_p=="s" or opc_p=="S":
        cod=input("Introduce codigo: ")
        ahorro=res.aplicar_promo(cod)

    print("\n" + "-"*30)
    print("TICKET FINAL #707 ><")
    print("----------------------------")
    print("Usuario:",usr.nombre)
    print("Asientos:",res.asientos)
    print("Cine: $",res.montoTotal)
    print("Dulceria: $",res.comidaTotal)
    print("Descuento: -$ ",ahorro)
    print("TOTAL: $",res.montoTotal+res.comidaTotal)
    print("----------------------------")
    
    cont=input("\nrealizar otra venta?(s/n): ")
    if cont=="n" or cont=="N":
        reserva=False

usr.logout()