import pyautogui
from time import sleep

def clica_na_imagem(img):
    imagem = "imgs/" + img + '.png'
    sleep(1)
    local_imagem = pyautogui.locateOnScreen(imagem, confidence=0.8)
    return pyautogui.click(local_imagem)