from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.lang import Builder
import math

KV = """
BoxLayout:
    orientation: "vertical"

    Label:
        text: "TOPOGRAFIA PRO"
        font_size: 26
        size_hint_y: 0.1

    GridLayout:
        cols: 2
        size_hint_y: 0.25

        Button:
            text: "Distância / Azimute"
            on_release: app.tela_dist()

        Button:
            text: "Gabarito"
            on_release: app.tela_gabarito()

        Button:
            text: "Corte / Aterro"
            on_release: app.tela_cota()

        Button:
            text: "Esgoto / Pluvial"
            on_release: app.tela_esgoto()

        Button:
            text: "Área Terreno"
            on_release: app.tela_area()

    BoxLayout:
        id: tela
"""

class TopografiaApp(App):

    def formatar(self, valor):
        v = abs(valor)
        if v < 0.01:
            return f"{v*1000:.1f} MM"
        elif v < 1:
            return f"{v*100:.1f} CM"
        else:
            return f"{v:.3f} M"

    def build(self):
        return Builder.load_string(KV)

# ---------------- DISTÂNCIA ----------------
    def tela_dist(self):
        self.root.ids.tela.clear_widgets()
        box = BoxLayout(orientation="vertical")

        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.label import Label

        self.n1 = TextInput(hint_text="Norte 1")
        self.e1 = TextInput(hint_text="Leste 1")
        self.n2 = TextInput(hint_text="Norte 2")
        self.e2 = TextInput(hint_text="Leste 2")

        resultado = Label(text="")

        def calc(instance):
            try:
                n1=float(self.n1.text); e1=float(self.e1.text)
                n2=float(self.n2.text); e2=float(self.e2.text)

                dN=n2-n1; dE=e2-e1
                dist=math.sqrt(dN**2+dE**2)

                az=math.degrees(math.atan2(dE,dN))
                if az<0: az+=360

                resultado.text=(f"Distância: {self.formatar(dist)}\n\n"
                                f"Azimute: {az:.4f}°\n\n"
                                f"ΔN: {self.formatar(dN)}\n"
                                f"ΔE: {self.formatar(dE)}")
            except:
                resultado.text="Erro valores"

        btn=Button(text="Calcular"); btn.bind(on_press=calc)

        for w in (self.n1,self.e1,self.n2,self.e2,btn,resultado):
            box.add_widget(w)

        self.root.ids.tela.add_widget(box)

# ---------------- GABARITO ----------------
    def tela_gabarito(self):
        self.root.ids.tela.clear_widgets()
        box=BoxLayout(orientation="vertical")

        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.label import Label

        self.np=TextInput(hint_text="Norte projeto")
        self.ep=TextInput(hint_text="Leste projeto")
        self.nc=TextInput(hint_text="Norte coletado")
        self.ec=TextInput(hint_text="Leste coletado")

        resultado=Label(text="")

        def calc(i):
            try:
                np=float(self.np.text); ep=float(self.ep.text)
                nc=float(self.nc.text); ec=float(self.ec.text)

                dN=np-nc; dE=ep-ec
                total=math.sqrt(dN*2+dE*2)

                lado="DIREITA" if dE>0 else "ESQUERDA"
                frente="FRENTE" if dN>0 else "TRÁS"

                resultado.text=(f"Fora: {self.formatar(total)}\n\n"
                                f"Andar: {lado}\n"
                                f"Ir para: {frente}")
            except:
                resultado.text="Erro valores"

        btn=Button(text="Calcular"); btn.bind(on_press=calc)

        for w in (self.np,self.ep,self.nc,self.ec,btn,resultado):
            box.add_widget(w)

        self.root.ids.tela.add_widget(box)

# ---------------- CORTE ----------------
    def tela_cota(self):
        self.root.ids.tela.clear_widgets()
        box=BoxLayout(orientation="vertical")

        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.label import Label

        self.atual=TextInput(hint_text="Cota atual")
        self.proj=TextInput(hint_text="Cota projeto")

        resultado=Label(text="")

        def calc(i):
            try:
                a=float(self.atual.text); p=float(self.proj.text)
                dif=p-a
                if dif>0:
                    resultado.text=f"Aterrar: {self.formatar(dif)}"
                elif dif<0:
                    resultado.text=f"Cortar: {self.formatar(abs(dif))}"
                else:
                    resultado.text="Cota OK"
            except:
                resultado.text="Erro valores"

        btn=Button(text="Calcular"); btn.bind(on_press=calc)

        for w in (self.atual,self.proj,btn,resultado):
            box.add_widget(w)

        self.root.ids.tela.add_widget(box)

# ---------------- ESGOTO ----------------
    def tela_esgoto(self):
        self.root.ids.tela.clear_widgets()
        box=BoxLayout(orientation="vertical")

        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.label import Label

        self.c1=TextInput(hint_text="Cota inicial")
        self.c2=TextInput(hint_text="Cota final")
        self.dist=TextInput(hint_text="Distância")

        resultado=Label(text="")

        def calc(i):
            try:
                c1=float(self.c1.text); c2=float(self.c2.text)
                d=float(self.dist.text)

                queda=c1-c2
                por_m=queda/d
                porc=por_m*100
                cm_m=por_m*100

                resultado.text=(f"Queda/m: {por_m:.4f}\n"
                                f"CM por metro: {cm_m:.2f} CM\n"
                                f"Declividade: {porc:.2f}%")
            except:
                resultado.text="Erro valores"

        btn=Button(text="Calcular"); btn.bind(on_press=calc)

        for w in (self.c1,self.c2,self.dist,btn,resultado):
            box.add_widget(w)

        self.root.ids.tela.add_widget(box)

# ---------------- AREA ----------------
    def tela_area(self):
        self.root.ids.tela.clear_widgets()
        box=BoxLayout(orientation="vertical")

        from kivy.uix.textinput import TextInput
        from kivy.uix.button import Button
        from kivy.uix.label import Label

        info=Label(text="Digite: N,E por linha (ex: 1000,2000)")
        self.coords=TextInput(hint_text="Uma coordenada por linha", multiline=True)

        resultado=Label(text="")

        def calc(i):
            try:
                linhas=self.coords.text.strip().split("\\n")
                pts=[]
                for l in linhas:
                    n,e=l.split(",")
                    pts.append((float(n),float(e)))

                area=0
                for i in range(len(pts)):
                    x1,y1=pts[i]
                    x2,y2=pts[(i+1)%len(pts)]
                    area+=x1*y2-x2*y1

                area=abs(area)/2
                resultado.text=f"Área: {area:.2f} m²"
            except:
                resultado.text="Erro coordenadas"

        btn=Button(text="Calcular Área"); btn.bind(on_press=calc)

        for w in (info,self.coords,btn,resultado):
            box.add_widget(w)

        self.root.ids.tela.add_widget(box)

TopografiaApp().run()
