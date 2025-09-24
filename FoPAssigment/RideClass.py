import numpy as np
import matplotlib.pyplot as plt


class Ride():
    """Class to represent Pirate rides in showground"""

    def __init__(self, xpos, ypos, height, width, fcolor, scolor):
        self.xpos = xpos
        self.ypos = ypos
        self.height = height
        self.width = width
        self.fcolor = fcolor
        self.scolor = scolor
        self.ship_xoffset = 0
        self.ship_yoffset = 0  # Fixed typo

    def get_boundary(self):
        return (self.xpos, self.ypos, self.xpos + self.width, self.ypos + self.height)


    def plot_me(self, p):
        #box frame
        x_coordinates=[self.xpos,self.xpos+self.width,self.xpos+self.width,self.xpos,self.xpos]
        y_coordinates=[self.ypos,self.ypos,self.ypos+self.height,self.ypos+self.height,self.ypos]
        p.plot(x_coordinates, y_coordinates, color=self.fcolor)

    def step_change(self, value):
        max_angle = np.pi/4
        frequency = 0.8
        pendulum_length = 10  # Fixed spelling

        angle = max_angle *np.sin(frequency * value +10)

        self.ship_xoffset = pendulum_length * np.sin(angle)
        self.ship_yoffset = -pendulum_length * (1-np.cos(angle))  # Fixed variable name


class Pirate(Ride):
    def __init__(self, xpos, ypos, height, width, fcolor, scolor):
        super().__init__(xpos, ypos, height, width, fcolor, scolor)
    
    def get_boundary(self):
        return super().get_boundary()
    
    def plot_me(self, p):
        #box frame
        super().plot_me(p)
        frame_x = np.array([50, 40, 45, 55, 60, 50, 40, 48, 52, 60])
        frame_y = np.array([62.5, 49, 47, 47, 49, 62.5, 49,37.5, 37.5, 49])

        fx = (frame_x - frame_x.min()) / (frame_x.max() - frame_x.min())
        fy = (frame_y - frame_y.min()) / (frame_y.max() - frame_y.min())

        frame_xs = self.xpos + fx * self.width + self.ship_xoffset
        frame_ys = (self.ypos + fy * self.height * 0.85 + self.height * 0.15) + self.ship_yoffset  # Fixed variable name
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
        super().step_change(value)


class Merrygo(Ride):
    
    def __init__(self, xpos, ypos, height, width, fcolor, scolor):
        super().__init__(xpos, ypos, height, width, fcolor, scolor)  
        self.rotation_angle = 0

    def get_boundary(self):
        return super().get_boundary()
    
    def plot_me(self, p):
        super().plot_me(p)

        center_x = self.xpos + self.width/2 + self.ship_xoffset
        center_y = (self.ypos + self.height/2) + self.ship_yoffset
        radius = min(self.width, self.height) * 0.3
        
        # Main circular platform
        circle = plt.Circle((center_x, center_y), radius, fill=False, color=self.fcolor, linewidth=2)
        p.gca().add_patch(circle)

        # Add rotating horses/seats around the circle
        num_horses = 6
        horse_radius = radius * 0.8
        
        for i in range(num_horses):
            # Calculate position of each horse, adding rotation_angle for animation
            angle = (2 * np.pi * i / num_horses) + self.rotation_angle
            horse_x = center_x + horse_radius * np.cos(angle)
            horse_y = center_y + horse_radius * np.sin(angle)
            
            # Draw simple horse/seat representation
            plt.plot(horse_x, horse_y, 'o', color=self.scolor, markersize=8)
            
        # Add center pole
        plt.plot(center_x, center_y, 's', color=self.fcolor, markersize=6)


    def step_change(self, value):
        rotation_speed = 0.5  # Adjust speed as needed
        self.rotation_angle = rotation_speed * value


class BumperCar(Ride):
    def __init__(self, xpos, ypos, height, width, fcolor, scolor):
        super().__init__(xpos, ypos, height, width, fcolor, scolor)
        self.cx = self.xpos + self.width / 2
        self.cy = self.ypos + self.height / 2
        # Movement velocity
        self.vx = 0.8  # can be positive or negative
        self.vy = 0.8

    def get_boundary(self):
        return super().get_boundary()
    
    def plot_me(self, p):
        super().plot_me(p)  # draw the bounding box

        cx = self.cx  # <-- use current position
        cy = self.cy

        # --- Main body (rectangle approximation) ---
        body_x = [cx - self.width*0.3, cx + self.width*0.3, cx + self.width*0.3, cx - self.width*0.3, cx - self.width*0.3]
        body_y = [cy - self.height*0.2, cy - self.height*0.2, cy + self.height*0.2, cy + self.height*0.2, cy - self.height*0.2]
        p.plot(body_x, body_y, color=self.fcolor, linewidth=2)

        # --- Wheels (as small points) ---
        wheel_offsets = [(-0.25, -0.2), (0.25, -0.2), (-0.25, 0.2), (0.25, 0.2)]
        for ox, oy in wheel_offsets:
            wx = cx + ox * self.width
            wy = cy + oy * self.height
            p.plot(wx, wy, "o", color=self.scolor, markersize=6)

        # --- Steering column (as a vertical line) ---


    def step_change(self, value):
         # Update position
        self.cx += self.vx
        self.cy += self.vy

        # Bounce off box boundaries
        left, bottom, right, top = self.get_boundary()
        margin_x = self.width * 0.3
        margin_y = self.height * 0.25

        if self.cx + margin_x > right or self.cx - margin_x < left:
            self.vx *= -1  # bounce horizontally
        if self.cy + margin_y > top or self.cy - margin_y < bottom:
            self.vy *= -1  # bounce vertically




