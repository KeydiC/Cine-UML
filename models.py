class Persona:
    def __init__(self,id,nombre,email,tel):
        self.idPersona=id
        self.nombre=nombre
        self.email=email
        self.telefono=tel

    def login(self):
        print("\n- Sesion iniciada: ",self.nombre,"-")

    def logout(self):
        print("- Sesion cerrada: ",self.nombre,"-")

class Usuario(Persona):
    def __init__(self,idPersona,nombre,email,telefono,puntos):
        super().__init__(idPersona,nombre,email,telefono)
        self.puntosFidelidad=puntos

class Sala():
    def __init__(self,idEspacio,nombre,tipo,cap,lista):
        self.idEspacio=idEspacio
        self.nombre=nombre
        self.tipo=tipo
        self.capacidadTotal=cap
        self.ocupados=lista

class Pelicula():
    def __init__(self,titulo,duracion,clasif,gen):
        self.titulo=titulo
        self.duracion=duracion
        self.clasificacion=clasif
        self.genero=gen

class Funcion():
    def __init__(self,idF,peli,sala,hora,precio):
        self.idFuncion=idF
        self.pelicula=peli
        self.sala=sala
        self.horarioInicio=hora
        self.precioBase=precio

class Producto():
    def __init__(self,id,nom,precio,cant):
        self.id=id
        self.nom=nom
        self.precio=precio
        self.stock=cant

    def detalle(self):
        return self.id,".",self.nom,"$",self.precio,"(Stock:",self.stock,")"

class ZonaComida():
    def __init__(self,id,nombre,lista_prods):
        self.id=id
        self.nombre=nombre
        self.productos=lista_prods

    def vender_por_id(self,id_elegido):
        for i in self.productos:
            if i.id==id_elegido:
                if i.stock>0:
                    i.stock=i.stock-1
                    return i.precio
        return 0

class Reserva():
    def __init__(self,idR,usuario,funcion):
        self.idReserva=idR
        self.usuario=usuario
        self.funcion=funcion
        self.asientos=[]
        self.montoTotal=0
        self.comidaTotal=0

    def verificar_asientos(self,elegidos):
        for i in elegidos:
            if i in self.funcion.sala.ocupados:
                print("[ERROR]: El asiento",i,"esta ocupado.")
                return False
        self.asientos=elegidos
        for i in elegidos:
            self.funcion.sala.ocupados.append(i)
        self.montoTotal=len(elegidos)*self.funcion.precioBase
        return True

    def aplicar_promo(self,cod):
        if cod=="PROMO_ESTUDIANTE":
            ahorro=self.montoTotal*.20
            self.montoTotal=self.montoTotal-ahorro
            return ahorro
        return 0