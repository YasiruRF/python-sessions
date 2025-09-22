#
# Student Name : Ima Student
# Student ID   : 12345678
#
# showDemo.py - testing simulation of rides in a showground
#
import matplotlib.pyplot as plt
from showground import Pirate
import numpy as np

pirate1 = Pirate(40,60, 25, 25, fcolor=(175, 135,153), scolor=(19,50, 200))
pirate2 = Pirate(100,50, 50, 25, fcolor=(7, 120, 100), scolor=(50,100,100))
fig = plt.figure()
#plt.ion()
pirate1.plot_me(plt)
pirate2.plot_me(plt)

plt.xlim((0,200))
plt.ylim((0,200))
plt.title("Showground - Task 1")
plt.ylabel("Y")
plt.xlabel("X")
plt.show()

fig.savefig('task1.png')
plt.show()
# for t in range(1):
#     pirate1.step_change()
#     pirate1.plot_me(plt)
    
#     plt.xlim((0,200))
#     plt.ylim((0,200))

#     #plt.pause(0.5)
#     #plt.cla()
#     plt.show()

# #plt.ioff()
