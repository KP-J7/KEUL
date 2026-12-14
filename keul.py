'''KEUL Version 2.7(Release date: 14/12/2026)'''
import platform
import sys
import winreg
global s 
from math import*
def check(a,b):
    if a==b:
        return True
    else:
        return False
def prloop(t,n):
    for i in range (n):
        print(t)
def out(n):
    print(n)
def outln(n):
    print(n)
    print()
def onefill(n,s):
    s='1'*n+s
    return s
def cfill(c,n,s):
    s=c*n+s
    return s

def avrgOfArr(n):
    a = []
    for i in range(n):
        a.append(int(input()))
    s=0
    for i in range(n):
        s=s+a[i]
    return s/n
def maxInArr(n):
    a = []
    for i in range(n):
        a.append(int(input()))
    m=0
    for i in range(n):
        if a[i]>m:
            m=a[i]
    return m
def minInArr(n):
    a = []
    for i in range(n):
        a.append(int(input()))
    m=0
    for i in range(n):
        if a[i]<m:
            m=a[i]
    return m
def sumOfArr(n):
    a = []
    for i in range(n):
        a.append(int(input()))
    s=0
    for i in range(n):
        s=s+a[i]
    return s
def prodOfArr(n):
    a = []
    for i in range(n):
        a.append(int(input()))
    p=1
    for i in range(n):
        p=p*a[i]
    return p    
def tr(a):
    return trunc(a)
def frac(a):
    return a%1
def notev(a):
    if a%2!=0:
        return "YES"
    else:
        return "NO"
def isev(a):
    if a%2==0:
        return "YES"
    else:
        return "NO"
def r(a,b):
    return a%b
def subtr(a,b):
    return a-b
def dvn(a,b):
    return a/b
def multp(a,b):
    return a*b
def crt(a):
    return a*(1/3)
def trt(a):
    return a*(1/4)
def Euclid_alhor(a,b):
    while b != 0:
        a, b = b, a % b
        return abs(a)
def prel():
    print()
def fib(n):
    if n<=1:
        return n
    else:
        return fib(n-1)+fib(n-2)
def add(a,b):
    return a+b
def dlt(s,a):
    a.pop(s)
def throw(s,a):
    a.pop(s)
def println(n):
    print(n, end="\n")
def error():
    print("Error")
def new(b):
    return []*b
def cout(n):
    print(n)
def printf(n):
    print(n)
def cmp(n):
    return complex(n)
def pHW():
    print("Hello,World!")
def pp(i):
    return i+1
def mm(i):
    return i-1
def revd(a,b):
    return b/a
def fl(a):
    return float(a)
def unit(a):
    return int(a)
def line(a):
    return str(a)
def sym(a):
    return char(a)
def s(a):
    return str(a)
def f(a):
    return float(a)
def p(n):
    print(n)
def typing(n):
    print(n)
def pr(n):
    print(n)
def tp(n):
    print(n)
def typ(n):
    print(n)
def m(a,b):
    return a*b
def d(a,b):
    return a/b
def stick(s,a):
    a.append(s)
def st(a,b):
    return a**b
def circlesqr(r):
    return pi*r*r
def circlelnth(r):
    return 2*pi*r
def sqrsqr(a):
    return a*a
def sqrp(a):
    return 4*a
def sqrprgtrg(a,b):
    return (a*b)/2
def systsch(num,i):
    result = ''
    while num:
        result += str(num %i)
        num //= i
    return result[::-1]
def step(s):
    return s.clear()
def md(n):
    return abs(s)
def ln(n):
    return log(n)
def lg(n):
    return log10(n)
def binn(n):
    return bin(n)[2:]
def hexn(n):
    return hex(n)[2:]
def octn(n):
    return oct(n)[2:]
def symb(n):
    return chr(n)
def codsymb(n):
    return ord(n)
def fact(n):
    return factorial(n)
def root(n,k):
    return n**(1/k)
def rootst(n,k,m):
    return n**(m/k)
def simpleexpeq(x,z):
    return log(z,x)
def tg(x):
    return tan(x)
def ctg(x):
    return 1/(tan(x))
def sin2a(x):
    return 2*sin(x)*cos(x)
def nok(a,b):
    return lcm(a,b)
def nod(a,b):
    return gcd(a,b)
def bitesinbits(n):
    return n*8
def bitsinbites(n):
    return n/8
def kbinbites(n):
    return n*1024
def bitesinkb(n):
    return n/1024
def mbinkb(n):
    return n*1024
def kbinmb(n):
    return n/1024
def gbinmb(n):
    return n*1024
def mbingb(n):
    return n/1024
def tbingb(n):
    return n*1024 
def pbingb(n):
    return n*1024
def gbinpb(n):
    return n/1024
def bitsinkb(n):
    return n/(1024*8)
def imp(a,b):
    return a<=b
def equ(a,b):
    return a==b
def cl():
    return list()
def l(s):
    return len(a)
def srt(n):
    return sorted(n)
def revsrt(n):
    return sorted(n,reverse=True)
def bck(n):
    return n.pop()
def frc(n):
    return float(n)
def i(n):
    return int(n)
def squaresurfsphere(r):
    return 4*pi*r**2
def squaresurfcube(a):
    return 6*(a**2)
def spherevol(r):
    return (4/3)*pi*(r**3)
def osversion():   
    try:     
        version = {
            'platform': platform.platform(),
            'version': platform.version(),
            'release': platform.release(),
            'system': platform.system(),
            'arch': platform.architecture(),
            'machine': platform.machine(),
            'node': platform.node(),
            'processor': platform.processor()
        }
        return version
    except Exception as e:
        return {'error': str(e)}
def winver(): 
    version_info = osversion()    
    if 'error' in version_info:
            print(f"Error while getting OS informat: {version_info['ошибка']}")
    else:
        print("Operating System info:")
        print(f"System: {version_info['system']}") 
        print(f"Release: {version_info['release']}") 
        def get_windows_info():
            key_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                    display_version, _ = winreg.QueryValueEx(key, "DisplayVersion")  
                    current_build, _ = winreg.QueryValueEx(key, "CurrentBuild")     
                    return display_version, current_build
            except FileNotFoundError:
                return None, None
        display, build = get_windows_info()
        win_ver = sys.getwindowsversion()
        base_build = win_ver.build
        ubr = None
        key_path = r"SOFTWARE\Microsoft\Windows NT\CurrentVersion"
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                ubr, _ = winreg.QueryValueEx(key, "UBR")
        except FileNotFoundError:
            ubr = 0  
        full_build = f"{base_build}.{ubr}"         
        print(f"Update: {display}")
        print(f"Build: {full_build}")
        print(f"Architecture: {version_info['arch']}")      
        print(f"Machine: {version_info['machine']}")
        print(f"Node: {version_info['node']}")
        print(f"Processor: {version_info['processor']}") 
        if platform.system()=='Windows':
            print(f"Edition:{platform.win32_edition()}")    
if __name__ == '__main__':
    winver()