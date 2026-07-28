myCompiler
myCompiler
Python
Act3_MariaTrujillo_IDS_SyS
mctrujillom24
·
hace 1 segundo

Español

Recientes

M
mctrujillom24
Archivos
main.py
Sponsored: Guardsquare
Secure your mobile apps against attackers. See how Guardsquare provides industry-leading protection.
hubs.la
Ads by EthicalAds
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
print('Hello world!')
# =====================================================
# DISEÑO DE FILTROS DIGITALES
# Universidad
# =====================================================

# Importar librerías

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import butter, filtfilt, freqz

# =====================================================
# 1. CREACIÓN DE LA SEÑAL
# =====================================================

fs = 1000          # Frecuencia de muestreo
t = np.linspace(0,1,fs)

# Señal compuesta

senal = (np.sin(2*np.pi*50*t) +
         0.7*np.sin(2*np.pi*150*t) +
         0.5*np.sin(2*np.pi*300*t))

# Agregar ruido blanco

ruido = 0.6*np.random.randn(len(t))

senal_ruidosa = senal + ruido

# =====================================================
# 2. DISEÑO DE FILTROS BUTTERWORTH
# =====================================================

orden = 4

Ejecutar

Actualizar

Salida
Entrada