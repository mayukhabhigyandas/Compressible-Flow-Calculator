import math
from scipy.optimize import fsolve
gamma=float(input("Enter the value of Gamma: "))
variable = input("Enter the name of the input parameter (you have options: M1, M2, p2/p1, rho2/rho1, T2/T1, p02/p01, p1/p02): ")

def for_M1(M1):
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def for_M2(M2):
    M1=math.sqrt(((gamma-1)*M2**2+2)/(2*gamma*M2**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def for_p2_p1(p2_p1):
    M1=math.sqrt((p2_p1*(gamma+1)+gamma-1)/(2*gamma))
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def for_rho2_rho1(rho2_rho1):
    
    M1=math.sqrt(2/(((gamma+1)/rho2_rho1)-(gamma-1)))
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def temperature_ratio(M1):
    T2_T1 = ((2*gamma*M1**2)-(gamma-1))*(2+(gamma-1)*M1**2)/(((gamma+1)**2)*M1**2)
    return T2_T1

def find_M1(T2_T1_given):
    def equation(M1):
        return temperature_ratio(M1) - T2_T1_given

    M1_initial_guess = 2.0
    M1_solution = fsolve(equation, M1_initial_guess)
    return M1_solution[0]    

def for_T2_T1(T2_T1):
    M1=find_M1(T2_T1)
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    #T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def pressure_ratio(M1):
    p02_p01 = ((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    return p02_p01

def find_M1_2(p02_p01_given):
    def equation(M1):
        return pressure_ratio(M1) - p02_p01_given

    M1_initial_guess =2
    M1_solution = fsolve(equation, M1_initial_guess)
    return M1_solution[0]  

def for_p02_p01(p02_p01):
    M1=find_M1_2(p02_p01)
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    #p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")
    
def pressure_ratio1(M1):
    p1_p02 = ((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    return p1_p02

def find_M1_3(p1_p02_given):
    def equation(M1):
        return pressure_ratio1(M1) - p1_p02_given

    M1_initial_guess =1
    M1_solution = fsolve(equation, M1_initial_guess)
    
    return M1_solution[0] 

def for_p1_p02(p1_p02):
    M1=find_M1_3(p1_p02)
    M2=math.sqrt(((gamma-1)*M1**2+2)/(2*gamma*M1**2-(gamma-1)))
    p2_p1=(2*gamma*M1**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*M1**2)/(2+(gamma-1)*M1**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*M1**2))*M1**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*M1**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    #p1_p02=((((2*gamma*M1**2)/(gamma+1))-(gamma-1)/(gamma+1))**(1/(gamma-1)))*((((gamma+1)*M1**2)/2)**(-gamma/(gamma-1)))
    print(f"M1 = {M1}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"p1/p02 = {p1_p02}")

if(variable=="M1"):
    m1=float(input("Enter the value of M1: "))
    if 1<m1:
        for_M1(m1)
    else :
        print("M1 must be greater than 1")
    
if(variable=="M2"):
    m2=float(input("Enter the value of M2: "))
    if 0.37796447<m2<1:
        for_M2(m2)
    else:
        print("M2 must be between 0.37796447 and 1")
        
if(variable=="p2/p1"):
    p2_p1=float(input("Enter the value of p2/p1: "))
    if 1<p2_p1:
        for_p2_p1(p2_p1)
    else:
        print("p2/p1 must be greter than 1")
        
if(variable=="rho2/rho1"):
    rho2_rho1=float(input("Enter the value of rho2/rho1: "))
    if 1<rho2_rho1:
        for_rho2_rho1(rho2_rho1)
    else:
        print("rho2/rho1 must be greter than 1")
        
if(variable=="T2/T1"):
    T2_T1=float(input("Enter the value of T2/T1: "))
    if 1<T2_T1:
        for_T2_T1(T2_T1)
    else:
        print("T2/T1 must be greter than 1")
        
if(variable=="p02/p01"):
    p02_p01=float(input("Enter the value of p02/p01: "))
    if 0<p02_p01<1:
        for_p02_p01(p02_p01)
    else:
        print("p02/p01 must be less than 1")
        
if(variable=="p1/p02"):
    p1_p02=float(input("Enter the value of p1/p02: "))
    if 0<p1_p02<0.52828178:
        for_p1_p02(p1_p02)
    else:
        print("p1/p02 must be less than 1")