from customtkinter import*
from PIL import Image
import config.setting
import webbrowser


class REGISTRATION:
    def __init__(self,master):
        self.pays = [
    "Afghanistan", "Afrique du Sud", "Albanie", "Algérie", "Allemagne",
    "Andorre", "Angola", "Arabie Saoudite", "Argentine", "Arménie",
    "Australie", "Autriche", "Azerbaïdjan", "Bahamas", "Bahreïn",
    "Bangladesh", "Belgique", "Bénin", "Bhoutan", "Biélorussie",
    "Bolivie", "Bosnie-Herzégovine", "Botswana", "Brésil", "Bulgarie",
    "Burkina Faso", "Burundi", "Cambodge", "Cameroun", "Canada",
    "Cap-Vert", "Chili", "Chine", "Chypre", "Colombie",
    "Comores", "Congo", "Corée du Nord", "Corée du Sud", "Costa Rica",
    "Côte d'Ivoire", "Croatie", "Cuba", "Danemark", "Djibouti",
    "Égypte", "Émirats Arabes Unis", "Équateur", "Érythrée", "Espagne",
    "Estonie", "États-Unis", "Éthiopie", "Finlande", "France",
    "Gabon", "Gambie", "Géorgie", "Ghana", "Grèce",
    "Guinée", "Guinée-Bissau", "Haïti", "Honduras", "Hongrie",
    "Inde", "Indonésie", "Irak", "Iran", "Irlande",
    "Islande", "Israël", "Italie", "Jamaïque", "Japon",
    "Jordanie", "Kazakhstan", "Kenya", "Koweït", "Laos",
    "Lettonie", "Liban", "Liberia", "Libye", "Lituanie",
    "Luxembourg", "Madagascar", "Malaisie", "Mali", "Maroc",
    "Mexique", "Mongolie", "Mozambique", "Namibie", "Népal",
    "Niger", "Nigéria", "Norvège", "Nouvelle-Zélande", "Ouganda",
    "Pakistan", "Panama", "Paraguay", "Pays-Bas", "Pérou",
    "Philippines", "Pologne", "Portugal", "Qatar", "Roumanie",
    "Royaume-Uni", "Russie", "Rwanda", "Sénégal", "Serbie",
    "Sierra Leone", "Singapour", "Slovaquie", "Slovénie", "Somalie",
    "Soudan", "Sri Lanka", "Suède", "Suisse", "Syrie",
    "Tanzanie", "Tchad", "Thaïlande", "Togo", "Tunisie",
    "Turquie", "Ukraine", "Uruguay", "Venezuela", "Vietnam",
    "Yémen", "Zambie", "Zimbabwe"
]
        width = 1010
        height = 600

        # Dmensions de l'écran
        

        # Calcul position centre
        
        self.master = master
        screen_width = self.master.winfo_screenwidth()
        screen_height = self.master.winfo_screenheight()
        self.x = int((screen_width / 2) - (width / 2))
        self.y = int((screen_height / 2) - (height / 2))
        self.master.title('Register page')
        self.master.geometry(f"{width}x{height}+{self.x}+{self.y}")
        self.master.resizable(False,False)
        self.master.configure(fg_color=config.setting.ARRIERE_PLAN)
        self.nav_lik = CTkLabel(master=self.master,text='Inscription',font=CTkFont('Poppins',45,'bold'),text_color='#FFFFFF')
        self.nav_lik.place(x=390,y=10)
        # frame
        self.frame_cont = CTkFrame(master=self.master,
                                    fg_color=self.master.cget('fg_color'),
                                    corner_radius=12,
                                    # border_width=5
                                    bg_color="transparent"
                                    
                                    )
        self.frame_cont.grid(row=5,column=5,columnspan=3,padx=100, pady = 90)
        self.frame_left = CTkFrame(master=self.frame_cont,
                                    width=400,
                                    height=500,
                                    fg_color=config.setting.DIV_LEFT,
                                    corner_radius=12,
                                    # border_width=5
                                    bg_color="transparent"
                                    
                                    )
        self.frame_left.grid(row=1,column=2,padx=1)
        self.frame_right = CTkFrame(master=self.frame_cont,
                                    width=400,
                                    height=500,
                                    fg_color=config.setting.DIV_RIGHT,
                                    corner_radius=12,
                                    bg_color="transparent"
                                    # border_width=5
                                    
                                    )
        self.frame_right.grid(row=1,column=1,padx=1)
    def FRAME_FORMAT(self):
        # DIV_LEFT
        self.hero_lbl = CTkLabel(master=self.frame_left,text='Créer un compte',font=CTkFont("Poppins",22,"bold"),text_color=config.setting.HERO)
        self.hero_lbl.place(x=12,y=10)
        self.heros_lbl = CTkLabel(master=self.frame_left,text="Ou utilise ton compte email1",font=CTkFont("Poppins",12,'normal'),text_color=config.setting.USED_COT)
        self.heros_lbl.place(x=100,y=120)
        # forget
       
        # DIV_RIGHT
        self.hero_div1 = CTkLabel(master=self.frame_right,text="Bienvenue de nouveau !",font=CTkFont('Poppins',20,'bold'),text_color='#ffffff')
        self.hero_div1.place(x=60,y=180)
        self.hero_div = CTkLabel(master=self.frame_right,text="Pour rester connecté avec nous,\nveuillez vous connecter avec vos\n informations personnelles.",font=CTkFont('Poppins',13,'normal'),text_color='#ffffff')
        self.hero_div.place(x=60,y=220)

        pass
    def IMAGES(self):
        # DIV_LEFT
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "gmail.png")
        self.email1 = CTkImage(Image.open(self.image_path), size=(50,50))
        self.logbl1= CTkLabel(master=self.frame_left,image=self.email1,text='',cursor='hand2')
        self.logbl1.bind('<Button-1>')
        self.logbl1.place(x=90,y=50)
        ##################""""""""""
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "facebook.png")
        self.face = CTkImage(Image.open(self.image_path), size=(50,50))
        self.logbl11= CTkLabel(master=self.frame_left,image=self.face,text='',cursor='hand2')
        self.logbl11.bind('<Button-1>')
        self.logbl11.place(x=150,y=50)
        ###################
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "X.png")
        self.tx = CTkImage(Image.open(self.image_path), size=(50,50))
        self.logbl12= CTkLabel(master=self.frame_left,image=self.tx,text='',cursor='hand2')
        self.logbl12.bind('<Button-1>')
        self.logbl12.place(x=210,y=50)
    # champs de saisir
    def ENTRY_PARTS(self):
        self.mail_enter = CTkEntry(master=self.frame_left,width=300,height=50,fg_color=config.setting.DIV_LEFT,border_width=2,border_color=config.setting.ENTRY_INFO_BORDER,placeholder_text_color=config.setting.ENTRY_WORD,placeholder_text='gmail',text_color='#000000',corner_radius=12)
        self.mail_enter.place(x=50,y=160)
        self.mdp_enter = CTkEntry(master=self.frame_left,width=300,height=50,fg_color=config.setting.DIV_LEFT,border_width=2,border_color=config.setting.ENTRY_INFO_BORDER,placeholder_text='Mot de passe',placeholder_text_color=config.setting.ENTRY_WORD,text_color='#000000',corner_radius=12)
        self.mdp_enter.place(x=50,y=230)
        # confirme mdp
        self.mdp_cnfirm = CTkEntry(master=self.frame_left,width=300,height=50,fg_color=config.setting.DIV_LEFT,border_width=2,border_color=config.setting.ENTRY_INFO_BORDER,placeholder_text='Confirmer le mot de passe',placeholder_text_color=config.setting.ENTRY_WORD,text_color='#000000',corner_radius=12)
        self.mdp_cnfirm.place(x=50,y=300)
    
    # boutons
    def BUTTONS_PARTS(self):
        self.login_btn = CTkButton(master=self.frame_left,text="S'incrire",font=CTkFont('Poppins',22,'bold'),fg_color=config.setting.LOGIN_BUTTON,width=300,height=50,hover=False,cursor='hand2',text_color='#ffffff',corner_radius=12)
        self.login_btn.place(x=50,y=390)
        # S'inscrire
        self.connect_btn = CTkButton(master=self.frame_right,text="Connexion",font=CTkFont('Poppins',22,'bold'),fg_color=config.setting.DIV_RIGHT,width=300,height=50,hover=False,cursor='hand2',text_color='#ffffff',corner_radius=12,border_color='#ffffff',border_width=1,command=lambda:self.CONNEXION())
        self.connect_btn.place(x=50,y=320)
    def CONNEXION(self):
        for winget in self.master.winfo_children():
            winget.destroy()
        from ui.login import Login
        # Login(self.master)
        if __name__ == '__main__':
            root = CTk()
            self.object = Login(root)
            self.object.FRAME_FORME()
            self.object.IMAGE()
            self.object.ENTRY_PART()
            self.object.BUTTON_PART()
            root.mainloop()



        
