from customtkinter import*
from PIL import Image
import config.setting
 # loginpage
class Login:
    def __init__(self,root):
        self.root = root
        self.root.title('Login page')
        self.root.geometry('1010x600 +600-1300')
        self.root.resizable(False,False)
        self.root.configure(fg_color=config.setting.ARRIERE_PLAN)
        # frame
        self.frame_first = CTkFrame(master=self.root,
                                    fg_color=self.root.cget('fg_color'),
                                    corner_radius=12,
                                    # border_width=5
                                    bg_color="transparent"
                                    
                                    )
        self.frame_first.grid(row=5,column=5,columnspan=3,padx=100, pady = 50)
        self.frame_end = CTkFrame(master=self.frame_first,
                                    width=400,
                                    height=500,
                                    fg_color=config.setting.DIV_LEFT,
                                    corner_radius=12,
                                    # border_width=5
                                    bg_color="transparent"
                                    
                                    )
        self.frame_end.grid(row=1,column=1,padx=1)
        self.frame_start = CTkFrame(master=self.frame_first,
                                    width=400,
                                    height=500,
                                    fg_color=config.setting.DIV_RIGHT,
                                    corner_radius=12,
                                    bg_color="transparent"
                                    # border_width=5
                                    
                                    )
        self.frame_start.grid(row=1,column=2,padx=1)
        
