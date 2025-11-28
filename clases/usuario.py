class Usuario():
    def __init__(self,name,age):
        self.name = name
        self.age = age 
    
    def describir_usuario(self):
        for i,e in  zip(self.name, self.age):
            print(f"{i} tiene una edad de {e}")
            
    def saludar_dependiendo_la_edad(self):
         for i,e in  zip(self.name, self.age):
            if e >= 26:
                print(f"buenas que tal {i} maldonado")
            elif e <= 25 and e >= 20:
                print(f"buenas que tal {i} lozano")
            else:
                print(f"hola maria")

class Admin(Usuario):
    def __init__(self,name,age):
        super().__init__(name,age)
        self.privilegios = Privilegios() 
            
class Privilegios:
    def __init__(self):
         self.privilegios = ['puede anadir comentario',
                             'puede borrar comentario',
                             'puede vetar usuario'
                             ]
               
    def show_privilegios(self):
        for index,privilege in enumerate(self.privilegios,start = 1):
            print(index, privilege)
    
#create user  ----------------------------------
user_list_name = ['alan','maria','maldonado']
user_list_age = [25,15,26]

user = Usuario(user_list_name,user_list_age)
user.describir_usuario()
user.saludar_dependiendo_la_edad()


#i show privileges of the users --------------------------
user2 = Admin(user_list_name,user_list_age)
user2.privilegios.show_privilegios()

