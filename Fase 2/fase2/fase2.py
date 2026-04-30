# -*- coding: utf-8 -*-



#Pedro Hernández Bernaldo, 100432150, Grupo 81
#Alejandro Ranchal Samaniego, 100432239, Grupo 81

from binarysearchtree import BinarySearchTree

import csv      #read files csv, tsv
import os.path  #to work with files and directory https://docs.python.org/3/library/os.path.html
import queue    #package implementes a queueu, https://docs.python.org/3/library/queue.html
import re       #working with regular expressions

def checkFormatHour(time):
    """checks if the time follows the format hh:dd"""
    pattern = re.compile(r'\d{2}:\d{2}')  # busca la palabra foo
    
    if pattern.match(time):
        data=time.split(':')
        hour=int(data[0])
        minute=int(data[1])
        if hour in range(8,20) and minute in range(0,60,5):
            return True
    
    return False




#number of all possible appointments for one day
NUM_APPOINTMENTS=144

class Patient:
    """Class to represent a Patient"""
    def __init__(self,name,year,covid,vaccine,appointment=None):

        self.name=name
        self.year=year
        self.covid=covid
        self.vaccine=vaccine
        self.appointment=appointment     #string with format hour:minute

    def setAppointment(self,time):
        """gets a string with format hour:minute"""
        self.appointment=time
        
    def __str__(self):
        return self.name+'\t'+str(self.year)+'\t'+str(self.covid)+'\t'+str(self.vaccine)+'\t appointment:'+str(self.appointment)

    def __eq__(self,other):
        return  other!=None and self.name == other.name 



class HealthCenter2(BinarySearchTree):
    """Class to represent a Health Center. This class is a subclass of a binary search tree to 
    achive a better temporal complexity of its algorithms for 
    searching, inserting o removing a patient (or an appointment)"""


    def __init__(self,filetsv=None,orderByName=True):
        """
        This constructor allows to create an object instance of HealthCenter2. 
        It takes two parameters:
        - filetsv: a file csv with the information about the patients whe belong to this health center
        - orderByName: if it is True, it means that the patients should be sorted by their name in the binary search tree,
        however, if is is False, it means that the patients should be sorted according their appointments
        """

        #Call to the constructor of the super class, BinarySearchTree.
        #This constructor only define the root to None
        super(HealthCenter2, self).__init__()
        
        #Now we 
        if filetsv is None or not os.path.isfile(filetsv):
            #If the file does not exist, we create an empty tree (health center without patients)
            self.name=''
            #print('File does not exist ',filetsv)
        else: 
            order='by appointment'
            if orderByName:
                order='by name'

            #print('\n\nloading patients from {}. The order is {}\n\n'.format(filetsv,order))
            
            self.name=filetsv[filetsv.rindex('/')+1:].replace('.tsv','')
            #print('The name of the health center is {}\n\n'.format(self.name))
            #self.name='LosFrailes'

            fichero = open(filetsv)
            lines = csv.reader(fichero, delimiter="\t")
    
            for row in lines:
                #print(row)
                name=row[0] #nombre
                year=int(row[1]) #año nacimiento
                covid=False
                if int(row[2])==1:          #covid:0 o 1
                    covid=True
                vaccine=int(row[3])         #número de dosis
                try:
                    appointment=row[4]
                    if checkFormatHour(appointment)==False:
                        #print(appointment, ' is not a right time (hh:minute)')
                        appointment=None
                        
                except:
                    appointment=None    

                objPatient=Patient(name,year,covid,vaccine,appointment)
                #name is the key, and objPatient the eleme
                if orderByName:
                    self.insert(name,objPatient)
                else:
                    if appointment:
                        self.insert(appointment,objPatient)
                    else:
                        print(objPatient, " was not added because appointment was not valid!!!")
    
            fichero.close()





    def searchPatients(self,year=2021,covid=None,vaccine=None):
        """return a new object of type HealthCenter 2 with the patients who
        satisfy the criteria of the search (parameters). 
        The function has to visit all patients, so the search must follow a level traverse of the tree.
        If you use a inorder traverse, the resulting tree should be a list!!!"""

        result=HealthCenter2()
        if self._root==None: #si la ríz está vacía el centro no existe. Mejor caso
            print('El centro está vacío.')
            return False
        else:
            q=queue.Queue()
            q.put(self._root) #encolamos la raíz
            while q.empty()==False: #mientras tengamos elementos en la cola
                current=q.get() #desencolamos el elemento que ya hemos analizado
                if (current.elem.year<=year) and (current.elem.covid==covid or covid==None) and (current.elem.vaccine==vaccine or vaccine==None):
                    result.insert(current.key,current.elem) #si cumple con todas las condiciones lo insertamos en result
                if current.left!=None: #cuando ya hemos acabado con el elemento, pasamos a sus hijos (por individual), y si estos existen, los encolamos
                    q.put(current.left)
                if current.right!=None:
                    q.put(current.right)
        return result
            


    def vaccine(self,name,vaccinated):
        """This functions simulates the vaccination of a patient whose
        name is name. It returns True is the patient is vaccinated and False eoc"""
        paciente=self.find(name)
        if paciente is None: #buscamos el nombre del paciente, y si no lo encontramos, es que el paciente no existe. Mejor caso
            print("El paciente no existe.")
            return False
        if paciente.elem.vaccine==2:
            print("Este paciente ya ha recibido las 2 dosis.")
            self.remove(paciente.key) #si ha recibido las 2 dosis, lo eliminamos de nuestro centro y lo metemos en el centro vaccinated
            vaccinated.insert(paciente.key, paciente.elem)
            return False
        if paciente.elem.vaccine==1: #si solo ha recibido una dosis, le ponemos la segunda y le metemos dentro del centro vaccinated
            paciente.elem.vaccine=2
            self.remove(paciente.key)
            vaccinated.insert(paciente.key,paciente.elem)
            return True
        if paciente.elem.vaccine==0: #y si no ha recibido ninguna de las dosis, le ponemos la primera
            paciente.elem.vaccine=1
            return True
        return None


    def makeAppointment(self,name,time,schedule):
        """This functions makes an appointment 
        for the patient whose name is name. It functions returns True is the appointment 
        is created and False eoc """
        paciente=self.find(name)
        if paciente is None: 
            print("El paciente no existe.")
            return False
        if paciente.elem.vaccine==2:
            print("El paciente ya ha recibido las 2 dosis.")
            return False
        else:
            numeros=time.split(":") #creamos la variable numeros, que contiene el tiempo unicamente con números
            hora=int(numeros[0]) 
            minuto=int(numeros[1])
            if hora>19 or hora<8: #si la hora está por encima de las 19 o por debajo de las 8, no es una hora válida
                print("Hora no válida.")
                return False
            cita=schedule.find(time) #creamos nuestra cita
            if cita is None: #si la cita no existe, es decir, que está libre, la insertamos
                schedule.insert(time,paciente.elem)
                paciente.elem.appointment=time
                return True
            else: #si nuestra cita está ocupada, tenemos que encontrar la posición en la que queremos insertarla
                numeros=time.split(":")
                hora=int(numeros[0])
                minuto=int(numeros[1])
                siguienteCita=None #creamos una variable para referirnos a la siguiente cita posible
                encontrado=False #otra variable que nos servirá para salir del bucle en caso de hacer encontrado un hueco 
                cArriba=0 #y otra variable para almacenar cuantas citas tenemos por encima 
                while hora<=19 and encontrado==False:
                    minuto+=5 #vamos añadiendo minutos en multiplos de 5
                    if minuto==60: #si llegamos al minuto 60, reseteamos los minutos a 0 y le sumamos 1 a las horas 
                        hora+=1
                        minuto=0
                    if hora<10:
                        hora_str="0"+str(hora) #si la hora es menor que 10, por ejemplo 7, ponemos un 0 y después la hora; 7=07
                    else:
                        hora_str=str(hora) #si la hora es mayor que 10, lo dejamos igual
                    if minuto<10: #lo mismo hacemos con los minutos
                        minuto_str="0"+str(minuto)
                    else:
                        minuto_str=str(minuto)
                    cArriba=cArriba+1 #n de citas ocupadas
                    siguienteCita=hora_str+":"+minuto_str 
                    if schedule.find(siguienteCita) is None: #si la hora de la siguiente cita es None, significa que hemos encontrado una hora disponible, por lo que encontrado=True y salimos del bucle
                        encontrado=True
                    if hora==20:
                        siguienteCita=None
                hora=int(numeros[0])
                minuto=int(numeros[1])
                anteriorCita=None #variable para referirnos a la anterior cita posible
                encontrado=False 
                cAbajo=0 #variable que almacena cuantas citas tenemos por debajo
                while hora>=8 and encontrado==False: #mientras la hora sea mayor o igual que la hora mínima, le restamos 5 minutos
                    minuto-=5
                    if minuto==-5: #si el minuto es -5, ponemos los minutos en 55 y le restamos 1 a las horas
                        hora=hora-1
                        minuto=55
                    if hora<10:
                        hora_str="0"+str(hora)
                    else:
                        hora_str=str(hora)
                    if minuto<10:
                        minuto_str="0"+str(minuto)
                    else:
                        minuto_str=str(minuto)
                    cAbajo=cAbajo+1 #n de citas ocupadas
                    anteriorCita=hora_str+":"+minuto_str
                    if schedule.find(anteriorCita) is None: #si la hora de la anterior cita es None, significa que hemos encontrado una hora disponible, por lo que encontrado=True y salimos del bucle
                        encontrado=True
                    if hora==7:
                        anteriorCita=None
                        
                if anteriorCita is None and siguienteCita is None:
                    print("No hay citas disponibles.")
                    return False
                if anteriorCita is None or cArriba<cAbajo: 
                    schedule.insert(siguienteCita,paciente.elem)
                    paciente.elem.appointment=siguienteCita
                    return True
                else:
                    schedule.insert(anteriorCita,paciente.elem)
                    paciente.elem.appointment=anteriorCita
                    return True
                


if __name__ == '__main__':
    
    ###Testing the constructor. Creating a health center where patients are sorted by name
    o=HealthCenter2('data/LosFrailes2.tsv')
    o.draw()
    print()


    print('Patients who were born in or before than 1990, had covid and did not get any vaccine')
    result=o.searchPatients(1990, True,0)
    result.draw()
    print()

    print('Patients who were born in or before than 1990, did not have covid and did not get any vaccine')
    result=o.searchPatients(1990, False,0)
    result.draw()
    print()

    print('Patients who were born in or before than 1990 and got one dosage')
    result=o.searchPatients(1990, None,1)
    result.draw()
    print()

    print('Patients who were born in or before than 1990 and had covid')
    result=o.searchPatients(1990, True)
    result.draw()
    print()


    ###Testing the constructor. Creating a health center where patients are sorted by name
    schedule=HealthCenter2('data/LosFrailesCitas.tsv',False)
    schedule.draw(False)
    print()
    
    

    o.makeAppointment("Perez","08:00",schedule)
    o.makeAppointment("Losada","19:55",schedule)
    o.makeAppointment("Jaen","16:00",schedule)
    o.makeAppointment("Perez","16:00",schedule)
    o.makeAppointment("Jaen","16:00",schedule)

    o.makeAppointment("Losada","15:45",schedule)
    o.makeAppointment("Jaen","08:00",schedule)

    o.makeAppointment("Abad","08:00",schedule)
    o.makeAppointment("Omar","15:45",schedule)
    
    
    schedule.draw(False)

    vaccinated=HealthCenter2('data/vaccinated.tsv')
    vaccinated.draw(False)

    name='Ainoza'  #doest no exist
    result=o.vaccine(name,vaccinated)
    print("was patient vaccined?:", name,result)
    print('center:')
    o.draw(False)
    print('vaccinated:')
    vaccinated.draw(False)

    name='Abad'   #0 dosages
    result=o.vaccine(name,vaccinated)
    print("was patient vaccined?:", name,result)
    print('center:')
    o.draw(False)
    print('vaccinated:')
    vaccinated.draw(False)
    
   

    name='Font' #with one dosage
    result=o.vaccine(name,vaccinated)
    print("was patient vaccined?:", name,result)
    print('center:')
    o.draw(False)
    print('vaccinated:')
    vaccinated.draw(False)
    
    name='Omar' #with two dosage
    result=o.vaccine(name,vaccinated)
    print("was patient vaccined?:", name,result)
    print('center:')
    o.draw(False)
    print('vaccinated:')
    vaccinated.draw(False)
