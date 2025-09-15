import requests

try:
    
    ler  = requests.get("https://wiki.sj.ifsc.edu.br/images/4/4a/Ecoshower.txt")
    print(ler.text)

    with open("arquivo001.txt", "wb") as arquivo:
        arquivo.write(ler.content)
except Exception as e:
    print(f"Ocorreu um erro: {e}")