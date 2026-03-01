from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
import webbrowser

app = Ursina()

#PLEIN ECRAN 
window.fullscreen = True

#MENU

menu_parent = Entity(parent=camera.ui)
logo = Text("StoneBlock", parent=menu_parent, y=.35, scale=2, origin=(0,0))

def start_game():
    menu_parent.enabled = False
    spawn_game_world()  

def quit_game():
    application.quit()

def open_github():
    webbrowser.open("https://github.com/SDF-PROFESSIONEL")

Button("Jouer", scale=(.3,.1), y=.1, parent=menu_parent, on_click=start_game)
Button("GitHub", scale=(.3,.1), y=-.05, parent=menu_parent, on_click=open_github)
Button("Quitter", scale=(.3,.1), y=-.2, parent=menu_parent, on_click=quit_game)

# VARIABLES 

player = None
boxes = []

# FONCTION DE JEU 

def spawn_game_world():
    global player, boxes
    
   
    player = FirstPersonController()
    
    Sky()
    
    
    Audio("music.mp3", loop=True, autoplay=True, volume=1)
    
    
    Text("DEV : SDF.MP3", position=window.bottom_right + Vec2(0,0.05), origin=(1,0), scale=1.5, color=color.yellow)
    
  
    boxes = []
    for i in range(20):
        for j in range(20):
            box = Button(
                color=color.white,
                model='cube',
                position=(j,0,i),
                texture='grass.png',
                parent=scene,
                origin_y=0.5
            )
            boxes.append(box)

# CONSTRUCTION 

def input(key):
    if not player:
        return  

    for box in boxes:
        if box.hovered:
            if key == 'left mouse down':
                new = Button(
                    color=color.white,
                    model='cube',
                    position=box.position + mouse.normal,
                    texture='grass.png',
                    parent=scene,
                    origin_y=0.5
                )
                boxes.append(new)

            if key == 'right mouse down':
                boxes.remove(box)
                destroy(box)

app.run()