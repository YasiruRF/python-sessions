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

    def rgb(self, rgb):
        r,g,b = rgb
        return (r/255, g/255, b/255)

    def plot_me(self, p):
        x_coordinates=[self.xpos,self.xpos+self.width,self.xpos+self.width,self.xpos,self.xpos]
        y_coordinates=[self.ypos,self.ypos,self.ypos+self.height,self.ypos+self.height,self.ypos]
        p.plot(x_coordinates,y_coordinates, color=self.rgb(self.fcolor))

        frame_x = np.array([50, 40, 45, 55, 60, 50, 40, 48, 52, 60])
        frame_y = np.array([62.5, 49, 47, 47, 49, 62.5, 49,37.5, 37.5, 49])

        fx = (frame_x - frame_x.min()) / (frame_x.max() - frame_x.min())
        fy = (frame_y - frame_y.min()) / (frame_y.max() - frame_y.min())

        frame_xs = self.xpos + fx * self.width
        frame_ys = self.ypos + fy * self.height * 0.85 + self.height * 0.15
        plt.plot(frame_xs, frame_ys, color="black")

        frame_x1 = np.array([1,2,2.5,2.9,3,3.1,3.5,5,4,2])
        frame_y1 = np.array([1,3,4,4.8,5,4.8,4,1,3,3])

        a = ((frame_x1 - 1)*50) + 40
        b = ((frame_y1 - 1)*8.125) + 30

        fx1 = (a - a.min()) / (a.max() - a.min())
        fy1 = (b - b.min()) / (b.max() - b.min())
        a1 = self.xpos + fx1 * self.width
        b1 = self.ypos + fy1 * self.height
        plt.plot(a1,b1, self.rgb(self.scolor))

    def step_change(self):
        self.xpos = self.xpos + 10