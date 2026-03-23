import flet as ft
 
def main(page: ft.Page):
    def lucezitash(e):
        r=int(rslide.value)
        g=int(gslide.value)
        b=int(bslide.value)
        page.bgcolor = f"#{r:02x}{g:02x}{b:02x}"
    rslide=ft.Slider(value=0,label='!:]!',min=0,max=255,divisions=255,on_change=lucezitash)
    gslide=ft.Slider(value=0,label='!:]!',min=0,max=255,divisions=255,on_change=lucezitash)
    bslide=ft.Slider(value=0,label='!:]!',min=0,max=255,divisions=255,on_change=lucezitash)
    page.add(rslide,gslide,bslide)
 
ft. run(main=main)