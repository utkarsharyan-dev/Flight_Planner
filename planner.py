from flight import Flight
from flight import Heap
from flight import general_comparator as gc
import pdb

class Planner:
    def __init__(self, flights):
        """The Planner

        Args:
            flights (List[Flight]): A list of information of all the flights (objects of class Flight)
        """
        self.mid_flight_delay = 20
        maxi = max([f.start_city for f in flights])
        maxi2 = max([f.end_city for f in flights])
        n = max(maxi, maxi2)
        self.departure_flights = [[] for i in range(n+1)]
        self.arrival_flights = [[] for i in range(n+1)]
        for i in flights:
            self.departure_flights[i.start_city].append(i)
            self.arrival_flights[i.end_city].append(i)
        #creating an adjacency list
        for i in flights:
            for j in self.departure_flights[i.end_city]:                  #<=100 loops
                if(j.departure_time>=i.arrival_time+self.mid_flight_delay):
                    i.adjacency_list.append(j) #j is a potential next flight   

        self.flights = flights          

    
    def least_flights_earliest_route(self, start_city, end_city, t1, t2):
        """
        Return List[Flight]: A route from start_city to end_city, which departs after t1 (>= t1) and
        arrives before t2 (<=) satisfying: 
        The route has the least number of flights, and within routes with same number of flights, 
        arrives the earliest
        """
        #pdb.set_trace()
        if(start_city==end_city):
            return []
        L = self.departure_flights[start_city]
        final_ans = []
        least_flights=float('inf')
        best_arrival_time = float('inf')
        for i in L:
            if(i.departure_time<t1 or i.departure_time>t2): continue
            ans = BFS(i, end_city, self.flights)
            if(len(ans)==0): continue
            if(len(ans)<least_flights and ans[-1].arrival_time<=t2):
                final_ans=  ans
                least_flights = len(ans)
                best_arrival_time = ans[-1].arrival_time
            elif(len(ans)==least_flights):       
                if(ans[-1].arrival_time<=best_arrival_time and ans[-1].arrival_time<=t2):
                    final_ans = ans
                    least_flights = len(ans)
                    best_arrival_time = ans[-1].arrival_time
        return final_ans
    
    def cheapest_route(self, start_city, end_city, t1, t2):
        """
        Return List[Flight]: A route from start_city to end_city, which departs after t1 (>= t1) and
        arrives before t2 (<=) satisfying: 
        The route is a cheapest route
        """
        #pdb.set_trace()
        if(start_city == end_city): return []
        L = self.departure_flights[start_city]
        final_ans = []
        least_cost = float('inf')
        for i in L:
            if(i.departure_time<t1 or i.departure_time>t2): continue
            Dijkstra(i, self.flights, i.fare, cost_adder)
            
            least_flight = None
            for j in self.arrival_flights[end_city]:
                if(j.d<least_cost and j.arrival_time<=t2):
                    least_cost = j.d 
                    least_flight = j
            if(least_flight==None): continue
            ans = []
            v = least_flight
            while(v):
                ans.append(v)
                v = v.pred 
            final_ans = ans
        final_ans.reverse()
        return final_ans
    
    def least_flights_cheapest_route(self, start_city, end_city, t1, t2):
        """
        Return List[Flight]: A route from start_city to end_city, which departs after t1 (>= t1) and
        arrives before t2 (<=) satisfying: 
        The route has the least number of flights, and within routes with same number of flights, 
        is the cheapest
        """
        if(start_city==end_city): return []
        L = self.departure_flights[start_city]
        final_ans = []
        least_cost = [float('inf'), float('inf')] # first element counts number of flights, second the fare
        for i in L:
            if(i.departure_time<t1 or i.departure_time>t2): continue
            Dijkstra(i, self.flights, [1, i.fare], cf_adder)
            least_flight = None
            for j in self.arrival_flights[end_city]:
                if(j.d < least_cost and j.arrival_time<=t2):
                    least_cost = j.d
                    least_flight = j
            if(least_flight==None):
                continue
            ans = []
            v = least_flight
            while(v):
                ans.append(v)
                v = v.pred
            final_ans = ans
        final_ans.reverse()
        return final_ans        

def cost_adder(init_cost, from_flight, to_flight):
    return init_cost+to_flight.fare

def cf_adder(init_cost, from_flight, to_flight):
    return [init_cost[0]+1, init_cost[1]+to_flight.fare]

class Queue:
    def __init__(self):
        self.queue = []
        self.front_index = 0
        self.size = 0
        

    def enqueue(self, element):
        self.queue.append(element)
        self.size+=1
    
    def dequeue(self):
        ele = self.queue[self.front_index]
        self.front_index+=1
        self.size-=1
        return ele

    def front(self):
        return self.queue[self.front_index]
    
def BFS(s, end_city, flights): #s: source flight
    if(s.end_city==end_city): return [s]
    for i in flights:
        i.initialise()
    s.d = 1 #since one flight
    s.colour = "GREY"
    s.pred = None
    Q = Queue() #initialised the queue
    Q.enqueue(s)
    best_estimate = float('inf')
    possibilities = []
    
    while(Q.size>0):
        front = Q.dequeue()
        for i in front.adjacency_list:
            if(i.colour=="WHITE"):
                i.d = front.d+1
                i.colour = "GREY"
                i.pred = front
                Q.enqueue(i)
                if(i.end_city==end_city):
                    possibilities.append(i)
                    best_estimate = min(best_estimate, i.d)

        front.colour = "BLACK"
        if(Q.size>0):
            if(Q.front().d>best_estimate):
                break
    end_flight=  None
    best_arrival = float('inf')
    for i in possibilities:
        if(i.d == best_estimate):
            if(i.arrival_time<best_arrival):
                end_flight = i
                best_arrival = i.arrival_time
    if(end_flight==None): return []
    f = end_flight
    ans = []
    while(f):
        ans.append(f)
        f = f.pred
    ans.reverse()
    return ans

def Dijkstra(s, flights, initial_weight, addition):
    for i in range(len(flights)):
        flights[i].initialise()
        if(type(initial_weight)==list):
            flights[i].d = [float('inf'), float('inf')]
    
    s.d = initial_weight
    F = []
    for i in flights:
        F.append((i.d, i))
    Priority_Queue = Heap(gc,F)

    while(len(Priority_Queue)>0):
        x, fl = Priority_Queue.extract()
        if(fl.colour=="BLACK"): continue
        fl.colour = "BLACK"
        for i in fl.adjacency_list:
            if(i.d>addition(fl.d, fl, i)):
                i.d = addition(fl.d, fl, i)
                i.pred = fl
                Priority_Queue.insert((i.d, i))
            