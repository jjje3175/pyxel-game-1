import pyxel as px
import time as tm
class player:
    WALL_TILES=[(208,240),(224,240)]
    def __init__(self, x, y):
        self.x,self.y=x,y
        self.w,self.h=8,8
        self.speed=16
    def update(self):
        next_x,next_y=self.x,self.y
        if px.btnp(px.KEY_LEFT):next_x -= self.speed
        if px.btnp(px.KEY_RIGHT):next_x += self.speed
        if px.btnp (px.KEY_UP):next_y -= self.speed
        if px.btnp(px.KEY_DOWN):next_y += self.speed
        self.x,self.y=next_x,next_y
    def draw(self):
        px.blt(self.x,self.y,0,16,0,16,16,7)

class object:
    def __init__(self,x,y):
        self.x,self.y=x,y
    def update(self):
        pass
    def draw(self):
        px.blt(self.x,self.y,0,0,0,16,16,7)
class object2:
    def __init__(self,x,y):
        self.x,self.y=x,y
    def update(self):
        pass
    def draw(self):
        px.blt(self.x,self.y,0,0,0,16,16,7)
class object3:
    def __init__(self,x,y):
        self.x,self.y=x,y
    def update(self):
        pass
    def draw(self):
        px.blt(self.x,self.y,0,0,0,16,16,7)
class app:
    def __init__(self):
        px.init(250, 190)
        px.load("game.py.pyxres")
        self.object=object(16,48)
        self.object2=object2(64,64)
        self.object3=object3(32,112)
        self.player=player(16,16)
        self.time=30*30
        px.run(self.update, self.draw)
    def update(self):
        self.time-=1
        if self.time==0:
            print("Game Over") 
            quit()
        self.player.update()
        self.object.update()
        self.object2.update()
        self.object3.update()
        p_x=self.player.x+8
        p_y=self.player.y+8
        o_x=self.object.x+8
        o_y=self.object.y+8
        o_x2=self.object2.x+8
        o_y2=self.object2.y+8
        o_x3=self.object3.x+8
        o_y3=self.object3.y+8
        next_x,next_y=self.player.x,self.player.y
        # tile=px.tilemaps(0).pget
        # print(p_x,o_x,p_y,o_y)
        print(" ")
        if o_x-16<p_x<o_x+8 and o_y-8<p_y<o_y+8:
            if px.btnp(px.KEY_RIGHT):
                self.object.x+=16
                print("←")
        if o_x-8<p_x<o_x+16 and o_y-8<p_y<o_y+8:            
            if px.btnp(px.KEY_LEFT):
                self.object.x-=16
                print("→")
        if o_x-8<p_x<o_x+8 and o_y-16<p_y<o_y+8:            
            if px.btnp(px.KEY_DOWN):
                self.object.y+=16 
                print("↑")      
        if o_x-8<p_x<o_x+8 and o_y-8<p_y<o_y+16:            
            if px.btnp(px.KEY_UP):
                self.object.y-=16
                print("↓")



        if o_x2-16<p_x<o_x2+8 and o_y2-8<p_y<o_y2+8:
            if px.btnp(px.KEY_RIGHT):
                self.object2.x+=16
                print("←")
        if o_x2-8<p_x<o_x2+16 and o_y2-8<p_y<o_y2+8:            
            if px.btnp(px.KEY_LEFT):
                self.object2.x-=16
                print("→")
        if o_x2-8<p_x<o_x2+8 and o_y2-16<p_y<o_y2+8:            
            if px.btnp(px.KEY_DOWN):
                self.object2.y+=16 
                print("↑")      
        if o_x2-8<p_x<o_x2+8 and o_y2-8<p_y<o_y2+16:            
            if px.btnp(px.KEY_UP):
                self.object2.y-=16
                print("↓")



        if o_x3-16<p_x<o_x3+8 and o_y3-8<p_y<o_y3+8:
            if px.btnp(px.KEY_RIGHT):
                self.object3.x+=16
                print("←")
        if o_x3-8<p_x<o_x3+16 and o_y3-8<p_y<o_y3+8:            
            if px.btnp(px.KEY_LEFT):
                self.object3.x-=16
                print("→")
        if o_x3-8<p_x<o_x3+8 and o_y3-16<p_y<o_y3+8:            
            if px.btnp(px.KEY_DOWN):
                self.object3.y+=16 
                print("↑")      
        if o_x3-8<p_x<o_x3+8 and o_y3-8<p_y<o_y3+16:            
            if px.btnp(px.KEY_UP):
                self.object3.y-=16
                print("↓")

    def draw(self):
        px.cls(0)
        px.bltm(0,0,0,0,0,300,200)
        px.text(10, 10, f"Time: {(self.time*2)//60}",0)
        self.player.draw()
        self.object.draw()
        self.object2.draw()
        self.object3.draw()
app()