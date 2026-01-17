import pyautogui
import os
from time import sleep
from dotenv import load_dotenv 

from funcao_buscar_imagens import clica_na_imagem

load_dotenv()

SENHA_GOOGLE = os.getenv("SENHA_GOOGLE")



#abrir o chrome e deixar na pagina de busca do google
clica_na_imagem('icone_chrome')
sleep(1)
clica_na_imagem('icone_eduardo')
sleep(2)


#abrir a caixa de entrada de email
clica_na_imagem('icone_google_gmail')
sleep(4)

#abrir o iClinic
pyautogui.hotkey("ctrl", "t")
sleep(1)
clica_na_imagem('icone_iclinic')
sleep(4)
#clica_na_imagem('icone_entrar_iclinic')
#clearsleep(4)


#abrir o calendario do google
pyautogui.hotkey("ctrl", "t")
pyautogui.hotkey("ctrl", "l")
pyautogui.write("google calendar", interval=0.10)
sleep(1)
pyautogui.press("space")
pyautogui.press("enter")
sleep(5)
clica_na_imagem("icone_google_calendar")
sleep(4)

#abrir o google
pyautogui.hotkey("ctrl", "t")
sleep(2)
pyautogui.hotkey("ctrl", "l")
pyautogui.write("google", interval=0.10)
sleep(1)
pyautogui.press("space")
sleep(1)
pyautogui.press("backspace")
sleep(1)
pyautogui.press("enter")
sleep(2)
clica_na_imagem("icone_google")

#abrir um site de notícias globo.com
pyautogui.hotkey("ctrl", "t")
pyautogui.hotkey("ctrl", "l")
pyautogui.write("globo.com", interval=0.10)
sleep(1)
pyautogui.press("space")
pyautogui.press("enter")
sleep(4)

#abrir o whatsapp
pyautogui.hotkey("ctrl", "t")
pyautogui.hotkey("ctrl", "l")
pyautogui.write("web.whatsapp.com", interval=0.10)
sleep(1)
pyautogui.press("space")
pyautogui.press("enter")
sleep(4)
