import numpy as np
import matplotlib.pyplot as plt

class Pirate():
    """Class to represent Pirate rides in showground"""

    def __init__(self, xpos, ypos, height, width, fcolor, scolor):
        self.xpos = xpos
        self.ypos = ypos
        self.height = height
        self.width = width
        self.fcolor = fcolor
        self.scolor = scolor
        self.ship_xoffset = 0
        self.ship_yoffest = 0

    # def __init__(self, xpos, ypos, height, width):
    #     self.xpos = xpos
    #     self.ypos = ypos
    #     self.height = height
    #     self.width = width
    

    def plot_me(self, p):
        #box frame
        x_coordinates=[self.xpos,self.xpos+self.width,self.xpos+self.width,self.xpos,self.xpos]
        y_coordinates=[self.ypos,self.ypos,self.ypos+self.height,self.ypos+self.height,self.ypos]
        p.plot(x_coordinates, y_coordinates, color=self.fcolor)

        #Ship
        frame_x = np.array([50, 40, 45, 55, 60, 50, 40, 48, 52, 60])
        frame_y = np.array([62.5, 49, 47, 47, 49, 62.5, 49,37.5, 37.5, 49])

        fx = (frame_x - frame_x.min()) / (frame_x.max() - frame_x.min())
        fy = (frame_y - frame_y.min()) / (frame_y.max() - frame_y.min())

        frame_xs = self.xpos + fx * self.width + self.ship_xoffset
        frame_ys = (self.ypos + fy * self.height * 0.85 + self.height * 0.15) + self.ship_yoffest
        plt.plot(frame_xs, frame_ys, color="black")

        #Frame
        frame_x1 = np.array([1,2,2.5,2.9,3,3.1,3.5,5,4,2])
        frame_y1 = np.array([1,3,4,4.8,5,4.8,4,1,3,3])

        a = ((frame_x1 - 1)*50) + 40
        b = ((frame_y1 - 1)*8.125) + 30

        fx1 = (a - a.min()) / (a.max() - a.min())
        fy1 = (b - b.min()) / (b.max() - b.min())
        self.a1 = self.xpos + fx1 * self.width
        self.b1 = self.ypos + fy1 * self.height
        plt.plot(self.a1,self.b1, color = self.scolor)

    def step_change(self, value):
        max_angle = np.pi/4
        frequency = 0.8
        pendlum_lenght = 10

        angle = max_angle *np.sin(frequency * value +10)

        self.ship_xoffset = pendlum_lenght * np.sin(angle)
        self.ship_yoffset = -pendlum_lenght * (1-np.cos(angle))
