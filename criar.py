"""Junta as listas, verifica o resultado e grava publicar/blocklist.bin."""
import os, subprocess, sys, urllib.request
BASE = 'https://raw.githubusercontent.com/hagezi/dns-blocklists/main/wildcard/'
LISTAS = ['pro-onlydomains.txt', 'tif.mini-onlydomains.txt']      # a primeira é a principal
MAXIMO, MINIMO = 370_000, 150_000                                 # cabem cerca de 380 mil no ESP32-C3
NUNCA = 'google.com youtube.com github.com githubusercontent.com raw.githubusercontent.com whatsapp.net whatsapp.com instagram.com facebook.com microsoft.com apple.com samsung.com cgd.pt millenniumbcp.pt santander.pt novobanco.pt mbway.pt gov.pt portaldasfinancas.gov.pt netflix.com spotify.com steampowered.com'.split()

def ler(f): return {x.split('#')[0].strip().lower() for x in open(f, encoding='utf-8')} - {''}
def buscar(n):
    t = urllib.request.urlopen(BASE + n, timeout=120).read().decode()
    return {x.strip() for x in t.splitlines() if x.strip() and x[0] != '#'}
partes = [buscar(n) for n in LISTAS]; extra, permitir = ler('extra.txt'), ler('permitir.txt')
while True:
    tudo = (set().union(*partes) | extra) - permitir
    if len(tudo) <= MAXIMO or len(partes) == 1: break
    print('demasiado grande, fica sem', LISTAS[len(partes) - 1]); partes.pop()
mal = [d for d in NUNCA if any(d.split('.', i)[-1] in tudo for i in range(d.count('.') + 1))]
if not MINIMO <= len(tudo) <= MAXIMO: sys.exit(f'número de domínios estranho: {len(tudo)}. Nada foi publicado.')
if mal: sys.exit(f'a lista bloquearia sites essenciais: {mal}. Nada foi publicado.')
os.makedirs('publicar', exist_ok=True)
with open('tudo.txt', 'w') as f: f.write('\n'.join(sorted(tudo)))
subprocess.run([sys.executable, 'build_blocklist.py', 'publicar/blocklist.bin', 'tudo.txt'], check=True); os.remove('tudo.txt')
print(f'{len(tudo)} domínios')
