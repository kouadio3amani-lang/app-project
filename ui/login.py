from customtkinter import*
from PIL import Image
import config.setting
 # loginpage
class Login:
    def __init__(self,root):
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
        self.root = root
        self.root.title('Login page')
        self.root.geometry('1010x650 +1100-2800')
        self.root.resizable(False,False)
        self.root.configure(fg_color=config.setting.ARRIERE_PLAN)
        self.nav_cont = CTkLabel(master=self.root,text='Connexion',font=CTkFont('Poppins',45,'bold'),text_color='#FFFFFF')
        self.nav_cont.place(x=390,y=20)
        # frame
        self.frame_first = CTkFrame(master=self.root,
                                    fg_color=self.root.cget('fg_color'),
                                    corner_radius=12,
                                    # border_width=5
                                    bg_color="transparent"
                                    
                                    )
        self.frame_first.grid(row=5,column=5,columnspan=3,padx=100, pady = 130)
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
    def FRAME_FORME(self):
        self.hero_lbl = CTkLabel(master=self.frame_end,text='Heureux de vous revoir',font=CTkFont("Poppins",22,"bold"),text_color=config.setting.HERO)
        self.hero_lbl.place(x=12,y=10)
        self.heros_lbl = CTkLabel(master=self.frame_end,text="Ou utilise ton compte email",font=CTkFont("Poppins",12,'normal'),text_color=config.setting.USED_COT)
        self.heros_lbl.place(x=100,y=120)
        # forget
        self.forget_mdp = CTkButton(master=self.frame_end,text='Mot de passe oublié ?',font=CTkFont('Poppins',15,'normal'),text_color=config.setting.MDP_FORGET,cursor='hand2',fg_color=config.setting.DIV_LEFT,hover=False)
        self.forget_mdp.place(x=140,y=415)

        pass
    def IMAGE(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "gmail.png")
        self.email = CTkImage(Image.open(self.image_path), size=(50,50))
        self.loglb= CTkLabel(master=self.frame_end,image=self.email,text='')
        self.loglb.place(x=90,y=50)
        ##################""""""""""
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "facebook.png")
        self.book = CTkImage(Image.open(self.image_path), size=(50,50))
        self.loglb1= CTkLabel(master=self.frame_end,image=self.book,text='')
        self.loglb1.place(x=150,y=50)
        ###################
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        self.image_path = os.path.join(BASE_DIR,'..',"assets","img", "X.png")
        self.X = CTkImage(Image.open(self.image_path), size=(50,50))
        self.loglb2= CTkLabel(master=self.frame_end,image=self.X,text='')
        self.loglb2.place(x=210,y=50)
    # champs de saisir
    def ENTRY_PART(self):
        self.mail_enter = CTkEntry(master=self.frame_end,width=300,height=50,fg_color=config.setting.DIV_LEFT,border_width=2,border_color=config.setting.ENTRY_INFO_BORDER,placeholder_text_color=config.setting.ENTRY_WORD,placeholder_text='nom ou gmail',text_color='#000000')
        self.mail_enter.place(x=50,y=160)
        self.mdp_enter = CTkEntry(master=self.frame_end,width=300,height=50,fg_color=config.setting.DIV_LEFT,border_width=2,border_color=config.setting.ENTRY_INFO_BORDER,placeholder_text='Mot de passe',placeholder_text_color=config.setting.ENTRY_WORD,text_color='#000000')
        self.mdp_enter.place(x=50,y=220)
    
    # boutons
    def BUTTON_PART(self):
        self.login_btn = CTkButton(master=self.frame_end,text='Se Connecter',font=CTkFont('Poppins',22,'bold'),fg_color=config.setting.LOGIN_BUTTON,width=300,height=50,hover=False,cursor='hand2',text_color='#ffffff')
        self.login_btn.place(x=50,y=350)
        


        
