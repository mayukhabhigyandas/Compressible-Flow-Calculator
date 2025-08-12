import math
from scipy.optimize import fsolve
gamma=float(input("Enter the value of Gamma: "))
variable = input("Enter the name of the input parameter (you have options: mach number, T/T0, p/p0, rho/rho0, A/As(sub), A/As(sup), mach angle, P-M angle  ): ")

def for_mach(mach_no):
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")
    
def for_T_T0(T_T0):
    mach_no=math.sqrt((2/(gamma-1)) * ((1/T_T0)-1))
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")
    
def for_p_p(p_p0):
    mach_no=math.sqrt((2/(gamma-1)) * ((pow(1/p_p0,(gamma-1)/gamma))-1))
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")
    
def for_rho_rho(rho_rho0):
    mach_no=math.sqrt((2/(gamma-1)) * ((pow(1/rho_rho0,gamma-1))-1))
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")  

def subsonic_M(A_over_A_star):
    def equation(M):
        return (A_over_A_star - (1 / M) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * M**2))**((gamma + 1) / (2 * (gamma - 1))))
    M_initial_guess = 0.5  # Initial guess for subsonic flow
    M_solution = fsolve(equation, M_initial_guess)
    return M_solution[0]    

def for_A_As_sub(a_as):
    mach_no=subsonic_M(a_as)
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    
def supersonic_M(A_over_A_star):
    def equation(M):
        return (A_over_A_star - (1 / M) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * M**2))**((gamma + 1) / (2 * (gamma - 1))))
    M_initial_guess = 2 # Initial guess for subsonic flow
    M_solution = fsolve(equation, M_initial_guess)
    return M_solution[0]    

def for_A_As_sup(a_as):
    mach_no=supersonic_M(a_as)
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")
    
def for_mach_angdeg(mach_angdeg):
    mach_no=1/math.sin(math.radians(mach_angdeg))
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    #mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")
    
    
def mach_n(PM):
    def equation(M):
        return (PM - math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (M**2 - 1))) - math.atan(math.sqrt(M**2 - 1))))
    M_initial_guess = 2 # Initial guess for subsonic flow
    M_solution = fsolve(equation, M_initial_guess)
    return M_solution[0]    

def for_PM(PM):
    mach_no=mach_n(PM)
    p_p0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    p_ps = pow((gamma+1)/2, gamma/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-gamma/(gamma-1))
    rho_rho0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    rho_rhos = pow((gamma+1)/2, 1/(gamma-1))*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1/(gamma-1))
    T_Ts = pow((gamma+1)/2, 1)*pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    T_T0 = pow(1+(((gamma-1)*pow(mach_no,2))/2),-1)
    A_As = (1 / mach_no) * ((2 / (gamma + 1)) * (1 + (gamma - 1) / 2 * mach_no**2))**((gamma + 1) / (2 * (gamma - 1)))
    mach_angdeg = math.degrees(math.asin(1 / mach_no))
    pm_angdeg = math.degrees(math.sqrt((gamma + 1) / (gamma - 1)) * math.atan(math.sqrt((gamma - 1) / (gamma + 1) * (mach_no**2 - 1))) - math.atan(math.sqrt(mach_no**2 - 1)))
    print(f"Mach Number = {mach_no}")
    print(f"p/p0 = {p_p0}")
    print(f"p/p* = {p_ps}")
    print(f"rho/rho0 = {rho_rho0}")
    print(f"rho/rho* = {rho_rhos}")
    print(f"T/T0 = {T_T0}")
    print(f"T/T* = {T_Ts}")
    print(f"A/A* = {A_As}")
    print(f"mach angle = {mach_angdeg}")
    print(f"P-M angle = {pm_angdeg}")

if(variable=="mach number"):
    mach_no=float(input("Enter the value of Mach Number: "))
    if 0<mach_no:
        for_mach(mach_no)
    else :
        print("mach number must be greater than 0")
    
if(variable=="T/T0"):
    T_T0 = float(input("Enter the value of T/T0: "))
    if 0<T_T0<1:
        for_T_T0(T_T0)
    else :
        print("T/T0 must be between 0 and 1")
    
if(variable=="p/p0"):
    p_p0 = float(input("Enter the value of p/p0: "))
    if 0<p_p0<1:
        for_p_p(p_p0)
    else :
        print("p/p0 must be between 0 and 1")
    
    
if(variable=="rho/rho0"):
    rho_rho0 = float(input("Enter the value of rho/rho0: "))
    if 0<p_p0<1:
        for_rho_rho(rho_rho0)
    else :
        print("rho/rho0 must be between 0 and 1")
        
if(variable=="mach angle"):
    mach_angdeg = float(input("Enter the value of mach angle: "))
    if 0<mach_angdeg<90:
        for_mach_angdeg(mach_angdeg)
    else :
        print("mach angle must be between 0 and 90")
        
if(variable=="A/As(sub)"):
    a_as = float(input("Enter the value of A/A*(sub): "))
    if 1 < a_as:
        for_A_As_sub(a_as)
    else :
        print("mach angle must be greater than 0 ")
        
if(variable=="A/As(sup)"):
    a_as = float(input("Enter the value of A/A*(sub): "))
    if 1 < a_as:
        for_A_As_sup(a_as)
    else :
        print("mach angle must be greater than 0 ")
        
if(variable=="P-M angle"):
    PM = float(input("Enter the value of P-M angle: "))
    if 0 < PM < 130.454076:
       for_PM(PM)
    else :
       print("P-M angle must be between 0 and 130.454076")





