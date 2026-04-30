# PHASE1_2020
from dlist import DList, DNode

import csv
import os.path

class Patient:
    """Class to represent a Patient"""
    def __init__(self,name,year,covid,vaccine):
        self.name=name
        self.year=year
        self.covid=covid
        self.vaccine=vaccine
        
    def __str__(self):
        return self.name+'\t'+str(self.year)+'\t'+str(self.covid)+'\t'+str(self.vaccine)
    
    def __eq__(self, other):
        return self.name==other.name 


class HealthCenter(DList):
    """Class to represent a Health Center"""
    def __init__(self,filetsv=None):
        super(HealthCenter, self).__init__()

        if filetsv is None or not os.path.isfile(filetsv):
            self.name=''
        else: 
            print('loadimg the data for the health center from the file ',filetsv)
    
            self.name=filetsv.replace('.tsv','')
            tsv_file = open(filetsv)
            read_tsv = csv.reader(tsv_file, delimiter="\t")
            for row in read_tsv:
                name=row[0]
                year=int(row[1])
                covid=False
                
                if int(row[2])==1:
                    covid=True

                vaccine=int(row[3])
                self.addLast(Patient(name,year,covid,vaccine))
                

    def addPatient(self,patient):
        "add a new patient in alphabetic order"
        current = self._head #creamos un puntero para la cabeza de la lista
        end = self._tail #otro puntero para la cola de la lista
        metido = False #Para comprobar si ya hemos añadido al paciente dentro en lista
        if patient.name == current.elem.name or patient.name == end.elem.name: 
            metido = True
            print("Este paciente ya está registrado en el centro.")
        elif patient.name < current.elem.name: 
            self.addFirst(patient)
        elif patient.name > end.elem.name: 
            self.addLast(patient)
        
        else: 
            i =0 #creamos la variable i para recorrer toda la lista
            while i<self._size and metido==False: 

                if patient.name == current.elem.name: 
                    metido = True #por lo que metido = True 
                    print("Este paciente ya está registrado en el centro.")
                elif patient.name < current.elem.name: 
                    x = self.index(current.elem) 
                    self.insertAt(x,patient) 
                    metido = True
                else:
                    current = current.next 
                    i+=1


    def searchPatients(self,year,covid=None,vaccine=None):
        newCenter = HealthCenter() 
        if self._size==0: #si nos dan una lista vacía, devolvemos la lista vacía
            return newCenter
        current = self._head #creamos un puntero para recorrer la lista de pacientes
        while current is not None: #recorremos la lista hasta que no haya más pacientes
            if year>=current.elem.year: 
                if covid == current.elem.covid or covid==None: 
                #en el caso de que indiquemos covid = None, cogemos a todos los pacientes
                    if vaccine == None or vaccine==current.elem.vaccine: 
                        newCenter.addLast(current.elem) 
                        current = current.next #y pasamos al siguiente paciente
                    else:
                        current = current.next 
                else:
                    current = current.next
            else:
                current = current.next
        return newCenter 

                            
    def statistics(self):
        n_covid = 0 #creamos una variable para almacenar cada tipo de paciente. 
        n_covid70 = 0 #pacientes mayores de 70 años que ya han pasado el covid
        n_noVaccine = 0 #pacientes que no han recibido ningun dosis
        n_noVaccine70 = 0 #pacientes mayores de 70 años que no han recibido ninguna dosis
        n_vaccine1 = 0 #pacientes que han recibido la primera dosis
        n_vaccine2 = 0 #pacientes que han recibido las 2 dosis
        n_70 = 0 #pacientes mayores de 70 años
        if self._size==0:
            error = "Su centro de salud no tiene pacientes. \
                    No es posible calcular ningún porcentaje."
            return error
        current = self._head #creamos un puntero para recorrer la lista
        while current is not None: #recorremos la lista hasta que no queden pacientes. 
            if current.elem.year < 1950:
                n_70+= 1
            if current.elem.covid == True:
                n_covid+=1
            if current.elem.covid == True and current.elem.year<1950:
                n_covid70+=1
            if current.elem.vaccine==0:
                n_noVaccine+=1
            if current.elem.vaccine==0 and current.elem.year<1950:
                n_noVaccine70+=1
            if current.elem.vaccine==1:
                n_vaccine1+=1
            if current.elem.vaccine==2:
                n_vaccine2+=1
            current = current.next
        pn_covid =round(n_covid/self._size,2) 
        pn_covid70 =round(n_covid70/n_70,2)
        pn_noVaccine = round(n_noVaccine/self._size,2)
        pn_noVaccine70 = round(n_noVaccine70/n_70,2)
        pn_vaccine1 = round(n_vaccine1/self._size,2)
        pn_vaccine2 = round(n_vaccine2/self._size,2)
        #utilizamos la función round para redondear a 2 decimales
        return pn_covid,pn_covid70, pn_noVaccine,pn_noVaccine70,pn_vaccine1,pn_vaccine2


    def merge(self,other):
        newCenter = HealthCenter() 
        current = self._head #puntero centro invocante
        current2 = other._head #puntero centro other
        while current2 is not None or current is not None: 
            if current2 is not None and current is not None:
                if current2.elem.name == current.elem.name: 
                    newCenter.addLast(current.elem)
                    current = current.next
                    current2 = current2.next
            if current2 is not None and current is not None: 
                if current.elem.name < current2.elem.name: 
                    newCenter.addLast(current.elem)
                    current = current.next 
            if current2 is not None and current is not None:
                if current2.elem.name < current.elem.name: #este se trata del mismo caso comentado previamente pero a la inversa
                    newCenter.addLast(current2.elem)
                    current2 = current2.next
            if current2 is None and current is not None: #este caso junto al siguiente han sido creados en caso de que el puntero de una lista este en None y el otro en un paciente
                #en este caso en especifico, si current2 es None, es decir que ya hemos acabado de recorrer el centro other, hacemos addLast del paciente en el que nos encontremos en el centro invocante
                newCenter.addLast(current.elem)
                current = current.next
            if current2 is not None and current is None: #en este otro caso, hacemos lo mismo que en el anterior, solo que si current es None, añadimos el paciente current2 en el nuevo centro
                newCenter.addLast(current2.elem)
                current2 = current2.next
        return newCenter


    def minus(self,other):
        newCenter = HealthCenter() #creamos el nuevo centro 
        current = self._head # y 2 punteros auxiliares para recorrer cada una de las listas
        current2 = other._head
        if self._size == 0: #si el centro invocante está vacío, devolvemos el nuevo centro vacío
            return newCenter
        while current is not None: #creamos este bucle para añadir a todos los pacientes del centro invocante dentro del nuevo centro
            newCenter.addLast(current.elem)
            current = current.next
        if other._size ==0: #en el caso de que el otro centro esté vacío, devolvemos el nuevo centro, el cual contendrá a los pacientes del centro invocante, ya que lo hemos añadido antes
            return newCenter
        current0 = newCenter._head #creamos un puntero para el nuevo centro
        while current2 is not None: #este bucle lo utilizamos para recorrer toda la lista del centro other
        #Lo que vamos a hacer es: coger al primer paciente del centro other y compararlo con todos los pacientes del nuevo centro, en el caso de que coincida con alguno de los pacientes 
        #del nuevo centro,obtenemos la posición de ese paciente y lo sacamos de la lista. Este proceso lo repetimos con todos los pacientes del centro other.
            coincidencia = False #creamos esta variable para que, en el caso de detectar 2 pacientes iguales, el bule no tenga que seguir recorriendo la lista ya que suponemos que no puede haber un tercer paciente con el mismo nombre
            while current0 is not None and coincidencia == False: #mientras haya pacientes y no haya coincidencias (pacientes iguales)
                if current0.elem.name ==current2.elem.name:
                    x = newCenter.index(current0.elem) #obtenemos la posición del paciente repetido 
                    newCenter.removeAt(x) #y lo eliminamos 
                    coincidencia = True #hay 2 pacientes iguales, por que coincidencia = True y salimos del bucle para pasar al siguiente paciente del centro other
                current0 = current0.next
            current2 = current2.next #una vez hemos recorrido toda la lista, o hemos salido del bucle por coincidencia = True, pasamos al siguiente paciente del centro other
            current0 = newCenter._head #devolvemos el puntero a su posición inicial y repetimos el proceso, para seguir comparándolo con el resto de pacientes del  centro other
        return newCenter
        
       
    def inter(self,other):
        newCenter = HealthCenter() #creamos el nuevo centro y los puntero para ambas listas
        current = self._head
        current2 = other._head
        if self._size == 0: #si el centro invocante está vacío, devolvemos el nuevo centro vacío
            return newCenter
        if other._size ==0: #hacemos lo mismo en el caso de que other esté vacío
            return newCenter
        while current2 is not None:
            coincidencia = False #creamos esta variable para que, en el caso de detectar 2 pacientes iguales, no tenga que seguir recorriendo la lista
            while current is not None and coincidencia == False:
                if current.elem.name ==current2.elem.name:
                    newCenter.addLast(current.elem) #si detecta 2 pacientes iguales, añade el paciente del centro invocante dentro del nuevo centro
                    coincidencia = True #como ya hemos detectado 2 pacientes iguales, salimos del bucle, ya que de esta manera no tenemos que recorrer toda la lista
                current = current.next #vamos recorriendo la lista del dcentro invocante
            current2 = current2.next #pasamos al siguiente paciente del centro other
            current = self._head #devolvemos el puntero a su posición incial
        return newCenter

        
                
    
     
if __name__ == '__main__':
    gst=HealthCenter('data/LosFrailes.tsv')
    paciente1 = Patient("Zorrilla, Elsa", 1980, True,1)
    vst=HealthCenter('data/Libertad.tsv')


    print(gst.merge(vst))

    
    
    #Puedes añadir más llamadas a funciones para probarlas
    