class Flight:
    def __init__(self, flight_no, start_city, departure_time, end_city, arrival_time, fare):
        """ Class for the flights

        Args:
            flight_no (int): Unique ID of each flight
            start_city (int): The city no. where the flight starts
            departure_time (int): Time at which the flight starts
            end_city (int): The city no where the flight ends
            arrival_time (int): Time at which the flight ends
            fare (int): The cost of taking this flight
        """
        self.flight_no = flight_no
        self.start_city = start_city
        self.departure_time = departure_time
        self.end_city = end_city
        self.arrival_time = arrival_time
        self.fare = fare
        self.adjacency_list=[]
    
    def initialise(self):
        self.colour = "WHITE"
        self.d = float('inf')
        self.pred = None
        self.heap_index = None
        
"""
If there are n flights, and m cities:

1. Flight No. will be an integer in {0, 1, ... n-1}
2. Cities will be denoted by an integer in {0, 1, .... m-1}
3. Time is denoted by a non negative integer - we model time as going from t=0 to t=inf
"""

class Heap:
    '''
    Class to implement a heap with general comparison function
    '''
    
    def __init__(self, comparison_function, init_array):
        '''
        Arguments:
            comparison_function : function : A function that takes in two arguments and returns a boolean value
            init_array : List[Any] : The initial array to be inserted into the heap
        Returns:
            None
        Description:
            Initializes a heap with a comparison function
            Details of Comparison Function:
                The comparison function should take in two arguments and return a boolean value
                NOTE: If the comparison function returns True, it means that the first argument is to be considered smaller than the second argument
                If the comparison function returns False, it means that the first argument is to be considered greater than or equal to the second argument
        Time Complexity:
            O(n) where n is the number of elements in init_array
        '''
                
        # Write your code here
        self.array = list(init_array)
        self.comparator = comparison_function
        i=0
        n = len(self.array)
        for i in range(n-1, -1, -1):
            self.downheap(i)
        
    
    def __len__(self):
        return len(self.array)
        
        
    def insert(self, value): #Here, value is an object
        '''
        Arguments:
            value : Any : The value to be inserted into the heap
        Returns:
            None
        Description:
            Inserts a value into the heap
        Time Complexity:
            O(log(n)) where n is the number of elements currently in the heap
        '''
        self.array.append(value)
        self.upheap(len(self.array)-1)
        # Write your code here
    
    
    def extract(self):
        '''
        Arguments:
            None
        Returns:
            Any : The value extracted from the top of heap
        Description:
            Extracts the value from the top of heap, i.e. removes it from heap
        Time Complexity:
            O(log(n)) where n is the number of elements currently in the heap
        '''
        if(self.array==[]):
            return None
        ans = self.array[0]
        t = self.array[0]
        self.array[0] = self.array[-1]
        self.array[-1] = t
        self.array.pop()
        self.downheap(0)
        return ans
        # Write your code here
        
    
    def top(self):
        '''
        Arguments:
            None
        Returns:
            Any : The value at the top of heap
        Description:
            Returns the value at the top of heap
        Time Complexity:
            O(1)
        '''
        if(self.array==[]): return None
        return self.array[0]
        
        # Write your code here
        

    def downheap(self, index):
        i = index
        n = len(self.array)
        while(i<n):
            if(2*i+1>=n): break
            mini = 2*i+1
            if(2*i+2==n): mini = 2*i+1
            elif(self.comparator(self.array[2*i+1], self.array[2*i+2])): mini =2*i+1
            else: mini = 2*i+2

            if(self.comparator(self.array[i], self.array[mini])): break #It is smaller, till it is larger, go down
            else: 
                t = self.array[i]
                self.array[i] = self.array[mini]
                self.array[mini] = t
            i = mini
    
    def upheap(self, index):
        i = index
        while(i>0):
            par = (i-1)//2
            if(self.comparator(self.array[par], self.array[i])): #parent is smaller
                break
            else:
                t = self.array[par]
                self.array[par] = self.array[i]
                self.array[i] = t
                i = (i-1)//2

def general_comparator(a, b):
    if(a[0]<=b[0]):
        return True
    else:
        return False
    