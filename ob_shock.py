import math
from scipy.optimize import fsolve
gamma=float(input("Enter the value of Gamma: "))
M1=float(input("Enter the value of M1: "))
variable = input("Enter the name of the input parameter (you have options: turn angle(WS), wave angle, M1n ): ")

def cot(x):
    return 1 / math.tan(x)

def wave_angle(beta):
    term1=2*cot(math.radians(beta))
    term2=M1**2*((math.sin(math.radians(beta)))**2)-1
    term3=2+(M1**2*(gamma+math.cos(2*math.radians(beta))))
    Tu_an = math.degrees(math.atan(term1*term2/term3))
    return Tu_an

def find_beta(Tu_an_given):
    def equation(beta):
        return  wave_angle(beta) - Tu_an_given
    beta_initial_guess =40
    beta_solution = fsolve(equation, beta_initial_guess)
    return beta_solution[0]

def for_turnAngleWS(Tu_an):
    wave_an=find_beta(Tu_an)
    M2=(1 / math.sin(math.radians(wave_an) - math.radians(Tu_an))) * math.sqrt((1 + ((gamma - 1) / 2 * M1**2 * math.sin(math.radians(wave_an))**2) )/(gamma * M1**2 * math.sin(math.radians(wave_an))**2 - (gamma - 1) / 2))
    p2_p1=(2*gamma*(M1*math.sin(math.radians(wave_an)))**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*(M1*math.sin(math.radians(wave_an)))**2)/(2+(gamma-1)*(M1*math.sin(math.radians(wave_an)))**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*(M1*math.sin(math.radians(wave_an)))**2))*(M1*math.sin(math.radians(wave_an)))**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*(M1*math.sin(math.radians(wave_an)))**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    M1n=M1*math.sin(math.radians(wave_an))
    M2n=M2*math.sin(math.radians(wave_an) - math.radians(Tu_an))
    
    print(f"wave angle(WS) = {wave_an}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"M1n = {M1n}")
    print(f"M2n = {M2n}")
    
def for_waveAngle(wave_an):
    term1=2*cot(math.radians(wave_an))
    term2=M1**2*((math.sin(math.radians(wave_an)))**2)-1
    term3=2+(M1**2*(gamma+math.cos(2*math.radians(wave_an))))
    Tu_an = math.degrees(math.atan(term1*term2/term3))
    M2=(1 / math.sin(math.radians(wave_an) - math.radians(Tu_an))) * math.sqrt((1 + ((gamma - 1) / 2 * M1**2 * math.sin(math.radians(wave_an))**2) )/(gamma * M1**2 * math.sin(math.radians(wave_an))**2 - (gamma - 1) / 2))
    
    p2_p1=(2*gamma*(M1*math.sin(math.radians(wave_an)))**2-(gamma-1))/(gamma+1)
    rho2_rho1=((gamma+1)*(M1*math.sin(math.radians(wave_an)))**2)/(2+(gamma-1)*(M1*math.sin(math.radians(wave_an)))**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*(M1*math.sin(math.radians(wave_an)))**2))*(M1*math.sin(math.radians(wave_an)))**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*(M1*math.sin(math.radians(wave_an)))**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    M1n=M1*math.sin(math.radians(wave_an))
    M2n=M2*math.sin(math.radians(wave_an) - math.radians(Tu_an))
    
    print(f"wave angle(WS) = {wave_an}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"M1n = {M1n}")
    print(f"M2n = {M2n}")
    
def for_M1n(M1n):
    wave_an=math.degrees(math.asin(M1n/M1))
    
    term1=2*cot(math.radians(wave_an))
    term2=M1**2*((math.sin(math.radians(wave_an)))**2)-1
    term3=2+(M1**2*(gamma+math.cos(2*math.radians(wave_an))))
    Tu_an = math.degrees(math.atan(term1*term2/term3))
    
    M2=(1 / math.sin(math.radians(wave_an) - math.radians(Tu_an))) * math.sqrt((1 + ((gamma - 1) / 2 * M1**2 * math.sin(math.radians(wave_an))**2) )/(gamma * M1**2 * math.sin(math.radians(wave_an))**2 - (gamma - 1) / 2))
    
    p2_p1=(2*gamma*(M1*math.sin(math.radians(wave_an)))**2-(gamma-1))/(gamma+1)
    
    rho2_rho1=((gamma+1)*(M1*math.sin(math.radians(wave_an)))**2)/(2+(gamma-1)*(M1*math.sin(math.radians(wave_an)))**2)
    p02_p01=((((gamma+1)/(2*(1+((gamma-1)/2)*(M1*math.sin(math.radians(wave_an)))**2))*(M1*math.sin(math.radians(wave_an)))**2)**(gamma/(gamma-1)))*((((2*gamma/(gamma+1))*(M1*math.sin(math.radians(wave_an)))**2)-((gamma-1)/(gamma+1)))**(-1/(gamma-1))))
    T2_T1=p2_p1/rho2_rho1
    M1n=M1*math.sin(math.radians(wave_an))
    M2n=M2*math.sin(math.radians(wave_an) - math.radians(Tu_an))
    
    print(f"wave angle(WS) = {wave_an}")
    print(f"M2 = {M2}")
    print(f"p2/p1 = {p2_p1}")
    print(f"rho2/rho1 = {rho2_rho1}")
    print(f"p02/p01 = {p02_p01}")
    print(f"T2/T1 = {T2_T1}")
    print(f"M1n = {M1n}")
    print(f"M2n = {M2n}")

if(variable=="turn angle(WS)"):
    Tu_an=float(input("Enter the value of Turn angle (weak shock)): "))
    if 0<Tu_an<23:
        for_turnAngleWS(Tu_an)
    else :
        print("turn angle(WS) must be between 0 and 23")
        
if(variable=="wave angle"):
    wave_an=float(input("Enter the value of wave angle: "))
    for_waveAngle(wave_an)
    
    
if(variable=="M1n"):
    M1n=float(input("Enter the value of wave angle: "))
    if 1<M1n<M1:
        for_M1n(M1n)
    else :
        print("M1n must be between 1 and M1")