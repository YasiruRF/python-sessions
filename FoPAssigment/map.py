
import matplotlib.pyplot as plt
from RideClass import Pirate, Merrygo, BumperCar
import numpy as np

pirates = [
    Pirate(10,20, 30, 30, fcolor=(229/255, 255/255, 104/255), scolor="blue"),
    Pirate(100,120, 30, 30, fcolor="green", scolor="red"),
    Merrygo(50, 40, 50, 50, fcolor="pink", scolor="yellow"),
    BumperCar(120, 60, 50, 50, fcolor="red", scolor="green")
]

fig = plt.figure()

for t in range(30):
    
    for ship in pirates:
        ship.plot_me(plt)
        ship.step_change(t)
  
    plt.xlim((0,200))
    plt.ylim((0,200))

    plt.gca().set_facecolor((229/255, 255/255, 104/255))  # same as (0,1,0)

    plt.pause(0.5)
    plt.cla()
    

plt.ioff()
