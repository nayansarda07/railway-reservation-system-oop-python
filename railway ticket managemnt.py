class Passenger:
    def __init__(self,passenger_id,passenger_name,from_station,to_station,train):
        self.passenger_id=passenger_id
        self.passenger_name=passenger_name
        self.from_station=from_station
        self.to_station=to_station
        self.train=train

        self.ticket_status=None

    def book_ticket(self,clerk,train,qty,system):
        if qty<=0:
            raise ValueError("qty cannot be negative")
        return clerk.print_ticket(self,train,qty,system)

    def cancel_ticket(self,clerk,ticket,qty,system):
        if qty<=0:
            raise ValueError("qty cannot be negative")
        return clerk.print_cancel_ticket(self,ticket,qty,system)

    def check_ticket_status(self):
        return self.ticket_status

    def __str__(self):
        return f"Passenger ID: {self.passenger_id}, Passenger name: {self.passenger_name}, From: {self.from_station}, To: {self.to_station}, Train: {self.train.train_name}, Train No. :{self.train.train_number}, Ticket Status: {self.ticket_status}"
    
    def __repr__(self):
        return str(self)
    

class Train:
    def __init__(self,train_number,train_name):
        self.train_number=train_number
        self.train_name=train_name

        self.no_of_coaches=[]

    def train_ticket(self,passenger,qty,system):
        if qty<=0:
            raise ValueError("qty cannot be negative")
        
        for i in self.no_of_coaches:
            if i.available_seats>0 and i.available_seats-qty>=0:
                i.available_seats-=qty
                passenger.ticket_status="CONFIRMED"
                system.list_of_cnf.append(passenger)
                return Ticket("T101",passenger,self,i,Seat("19"),"CONFIRMED")
            
            elif i.available_seats==0 and i.available_rac_seats>0 and i.available_rac_seats-qty>=0:
                i.available_rac_seats-=qty
                passenger.ticket_status="RAC"
                system.list_of_rac.append(passenger)
                return Ticket("T101",passenger,self,i,Seat("19"),"RAC")
            
            else:
                pass

        else:
            passenger.ticket_status="WAITING"
            system.list_of_waiting.append(passenger)
            return Ticket("T101",passenger,self,None,None,"WAITING")

    def __str__(self):
        return f"Train Number: {self.train_number}, Train Name: {self.train_name}"
    
    def __repr__(self):
        return str(self)
    


class Coach:
    def __init__(self,coach_number,total_seats,total_rac_seats):
        if total_seats<=0 or total_rac_seats<0:
            raise ValueError("seats cannot be negive")
         
        self.coach_number=coach_number
        self.total_seats=total_seats
        self.total_rac_seats=total_rac_seats

        self.__available_seats=self.total_seats
        self.__available_rac_seats=self.total_rac_seats


    @property
    def available_seats(self):
        return self.__available_seats
    
    @available_seats.setter
    def available_seats(self,qty):
        if qty<0:
            raise ValueError("qty cannot be negative")
        self.__available_seats=qty
    
    @property
    def available_rac_seats(self):
        return self.__available_rac_seats
    
    @available_rac_seats.setter
    def available_rac_seats(self,qty):
        if qty<0:
            raise ValueError("qty cannot be negative")
        self.__available_rac_seats=qty

    def __str__(self):
        return f"Coach Number: {self.coach_number}, Total Seats: {self.total_seats}, Available Seats: {self.available_seats} Total Rac Seats: {self.total_rac_seats}, Available Rac Seats: {self.available_rac_seats}, Available Waiting Seats: {self.available_waiting_seats}"
    
    def __repr__(self):
        return str(self)
    

class Seat:
    def __init__(self,seat_number):
        if int(seat_number)<=0:
            raise ValueError("qty cannot be negative")
        self.seat_number=seat_number

    def __str__(self):
        return f"Seat NO: {self.seat_number}"
    
    def __repr__(self):
        return str(self)
    

class Ticket:
    def __init__(self,ticket_id,passsenger,train,coach,seat,ticket_type):
        self.ticket_id=ticket_id
        self.passsenger=passsenger
        self.train=train
        self.coach=coach
        self.seat=seat
        self.ticket_type=ticket_type

    def cancel_train_ticket(self,passenger,qty,system):
        if qty<=0:
            raise ValueError("qty cannot be negative")
        
        if self.ticket_type=="CONFIRMED":
            self.coach.available_seats+=qty
            passenger.ticket_status="CANCELLED"
            system.list_of_cnf.remove(passenger)
            if system.list_of_waiting:
                system.list_of_waiting[0].book_ticket(RailwayClerk(),self.train,qty)
                system.list_of_waiting.pop(0)
            else:
                if system.list_of_rac:
                    system.list_of_rac[0].book_ticket(RailwayClerk(), self.train,qty)
                    system.list_of_rac.pop(0)

        elif self.ticket_type=="RAC":
            self.coach.available_rac_seats+=qty
            passenger.ticket_status="RAC CANCELLED"
            system.list_of_rac.remove(passenger)
            if system.list_of_waiting:
                system.list_of_waiting[0].book_ticket(RailwayClerk(),self.train,qty)
                system.list_of_waiting.pop(0)
            else:
                if system.list_of_rac:
                    system.list_of_rac[0].book_ticket(RailwayClerk(), self.train,qty)
                    system.list_of_rac.pop(0)
            
        elif self.ticket_type=="WAITING":
            passenger.ticket_status="WAITING CANCELLED"
            system.list_of_waiting.remove(passenger)
            if system.list_of_waiting:
                system.list_of_waiting[0].book_ticket(RailwayClerk(),self.train,qty)
                system.list_of_waiting.pop(0)
            else:
                if system.list_of_rac:
                    system.list_of_rac[0].book_ticket(RailwayClerk(), self.train,qty)
                    system.list_of_rac.pop(0)

    def __str__(self):
        return f"Ticket ID: {self.ticket_id}, Passenger INFO: [{self.passsenger}], Train Info : [{self.train}], Coach INFO: [{self.coach}], Seat INFo: [{self.seat}]"
    
    def __repr__(self):
        return str(self)
    


class RailwayClerk:
    def __init__(self,clerk_id=None,clerk_name=None):
        self.clerk_id=clerk_id
        self.clerk_name=clerk_name

    def print_ticket(self,passenger,train,qty,system):
        ticket=train.train_ticket(passenger,qty,system)
        return ticket      

    def print_cancel_ticket(self,passenger,ticket,qty,system):
        ticket.cancel_train_ticket(passenger,qty,system)
        

    def __str__(self):
        return f"Clerk Id: {self.clerk_id}, Clerk Name: {self.clerk_name}"
    
    def __repr__(self):
        return str(self)
    

class RailwaySystem:
    def __init__(self):
        self.list_of_cnf=[]
        self.list_of_rac=[]
        self.list_of_waiting=[]

    def get_list(self,type):
        type=type.lower()
        if type=="confirm":
            print(self.list_of_cnf)
        elif type=="rac":
            print(self.list_of_rac)
        elif type=="waiting":
            print(self.list_of_waiting)



staff=RailwayClerk("C2526","Shyam")
manager=RailwaySystem()

t1=Train("101281","Shatabdi Express")
c1=Coach("S1",72,8)
t1.no_of_coaches.append(c1)

p1=Passenger("P101","Ram","Raipur","Durg",t1)
ticket1=p1.book_ticket(staff,t1,8,manager)
# print(ticket1)


manager.get_list("confirm")
p1.cancel_ticket(staff,ticket1,2,manager)