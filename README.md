# Ataque DoS sobre CDP (Cisco Discovery Protocol)
Script de Denegacion de Servicio (DOS) sobre el protocolo CDP de Cisco

## Objetivo del Script
Saturar la tabla de vecinos de un switch Cisco mediante la inyección masiva de identidades falsas, agotando los recursos de memoria y CPU del equipo.

## Topología y Parámetros
* **Gateway/Router:** 192.168.10.1
* **Atacante (Kali):** 192.168.10.3
* **Interfaz:** eth0
* **VLAN:** 99
* **MAC Multicast:** 01:00:0c:cc:cc:cc

## Requisitos
* Python 3 y Scapy instalado.
* Ejecutar con privilegios de Root (`sudo`).

## Medidas de Mitigación
* Desactivar CDP en puertos de usuario: `no cdp enable`.
* Desactivar el protocolo globalmente: `no cdp run`.

## Evidencias
<img width="804" height="213" alt="CDP" src="https://github.com/user-attachments/assets/cdec433b-27ff-4582-99f2-dd68ed1d6d45" />
Podemos ver como la tabla esta vacia antes del ataque
![Ejecutando Programa](Code.PNG)
Aqui estamos ejecutando el script
![Tabla Inundada](Poisoned.PNG)
Aqui ya vemos la tabla de vecinos llena de los mensajes que enviamos con el script

## Video Demostrativo
https://youtu.be/1A07QzB9X30
