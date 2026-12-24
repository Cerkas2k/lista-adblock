# Lista para o Cerkas AdBlock
Todas as quartas de madrugada cria uma lista nova e publica-a em:

    https://raw.githubusercontent.com/O-TEU-NOME/O-TEU-REPOSITORIO/lista/blocklist.bin

- `extra.txt`: domínios a bloquear além das listas
- `permitir.txt`: domínios que nunca devem entrar
- `criar.py`: junta, verifica e só publica se o resultado fizer sentido

Fontes: [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists) (Pro e TIF Mini), segundo a licença desse projeto.
`build_blocklist.py` vem de [esp32-c3-adblock](https://github.com/M-Abozaid/esp32-c3-adblock) (MIT, ver `LICENSE-original.txt`).
