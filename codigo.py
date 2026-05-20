# pip install pyautogui 

# Passo 1: Entrar no sistema da empresa
    # https://dlp.hashtagtreinamentos.com/python/intensivao/login
# Passo 2: Fazer login
# Passo 3: Importar a base de produtos pra cadastrar
# Passo 4: Cadastrar um produto
# Passo 5: Repetir o passo 4 até acabar a lista de produtos

import pyautogui
import time

#pyautogui.click #Clica
#pyautogui.write #Escreve um texto
#pyautogui.press #Pressiona uma tecla
#pyautogui.hotkey #Combinacao de teclas exemplo: ctrl + v

pyautogui.PAUSE = 1.1 #Tempo de espera entre cada comando 1 segundo

urlSistema = 'https://dlp.hashtagtreinamentos.com/python/intensivao/login'
email = 'pythonimpressionador@gmail.com'
senhaLogin = '123456789'

pyautogui.press('win')
pyautogui.write('opera')
pyautogui.press('enter')

pyautogui.write(urlSistema)
pyautogui.press('enter')
# fazer uma pausa para o site carregar
pyautogui.sleep(3) # eperar por 3 segundos

pyautogui.click(x=495, y=396)
pyautogui.write(email)
pyautogui.press('tab') #pressionar a tecla tab para ir para o campo
pyautogui.write(senhaLogin)
pyautogui.press('tab')
pyautogui.press('enter')
pyautogui.sleep(4) #esperar por 4 segundos para o sistema carregar

# pip install pandas openpyxl 
#pandas : serve para ler a base de dados 
#openpyxl : serve para ler o excel
import pandas

table = pandas.read_csv('produtos.csv')
print(table)

for linha in table.index:
    pyautogui.click(x=467, y=287)
    codigo = table.loc[linha, 'codigo']
    pyautogui.write(str(codigo))

    pyautogui.press('tab')
    marca = table.loc[linha, 'marca']
    pyautogui.write(str(marca))

    pyautogui.press('tab')
    tipo = table.loc[linha, 'tipo']
    pyautogui.write(str(tipo))

    pyautogui.press('tab')
    categoria = table.loc[linha, 'categoria']
    pyautogui.write(str(categoria))

    pyautogui.press('tab')
    precoUnitario = table.loc[linha, 'preco_unitario']
    pyautogui.write(str(precoUnitario))

    pyautogui.press('tab')
    custo = table.loc[linha, 'custo']
    pyautogui.write(str(custo))

    pyautogui.press('tab')
    obs = str(table.loc[linha, 'obs'])
    if obs != 'nan':
        pyautogui.write(obs)

    pyautogui.press('tab')
    pyautogui.press('enter')

    pyautogui.scroll(2000) #serve para dar scroll na tela, o valor negativo é para descer a tela, o valor positivo é para subir a tela
    pyautogui.sleep(0.5) 
    pyautogui.click(x=467, y=287)
    







