from customtkinter import*
from PIL import Image
import config.setting
 # loginpage
class Login:
    def __init__(self,root):
        self.root = root
        self.root.title('Login page')
        self.root.geometry('1010x600 +600-800')
        self.root.resizable(False,False)
        self.root.configure(fg_color=config.setting.ARRIERE_PLAN)
        pass
