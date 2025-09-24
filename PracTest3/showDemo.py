
import matplotlib.pyplot as plt
from showground import Pirate
import numpy as np

pirates = [
    Pirate(10,20, 30, 30, fcolor="orange", scolor="blue"),
    Pirate(100,120, 30, 30, fcolor="green", scolor="red")
]

fig = plt.figure()

for t in range(10):
    
    for ship in pirates:
        ship.plot_me(plt)
        ship.step_change(t)
  
    plt.xlim((0,200))
    plt.ylim((0,200))


    plt.pause(0.5)
    plt.cla()

plt.ioff()
