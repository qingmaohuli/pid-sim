import matplotlib.pyplot as plt


#assumptions: 
#Gravity is constant
#No air resistance
# THe rocket is a single point with no size or shape
#It only moves straight up and down, with no tilting
# dt is constant and small enough that acceleration barely changes within a step
#the ground is flat, and stop the instant upon reaching it

#PID controller
class PID_controller:

    def __init__(self, kp, ki, kd):
        





#Initial conditions
height= 100.00
velocity= 0.00
gravity= -9.81
dt= 0.01



times= []
velocities= []
heights= []

time= 0.00

while height > 0:
    times.append(time)
    heights.append(height)
    velocities.append(velocity)

    velocity = velocity + gravity*dt
    height = height + velocity*dt
    time = time + dt

   
print(f"Crashed at a velocity of {velocity} ms^-1 in {time}s ")


#Plotting graphs
#th
plt.plot(times, heights)
plt.xlabel("time")
plt.ylabel("height")
plt.show()

#tv
plt.plot(times, velocities)
plt.xlabel("time")
plt.ylabel("velocity")
plt.show()

#hv
plt.plot(heights, velocities)
plt.xlabel("height")
plt.ylabel("velocity")
plt.show()




    