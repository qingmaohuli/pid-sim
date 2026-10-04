import matplotlib.pyplot as plt

#assumptions: 
#Gravity is constant
#No air resistance
# THe rocket is a single point with no size or shape
#It only moves straight up and down, with no tilting
# dt is constant and small enough that acceleration barely changes within a step
#the ground is flat, and stop the instant upon reaching it

#aim
#hovering at 50 m 

class PID_controller:
    #store inital values
    def __init__ (self, kp, ki, kd):
        self.kp=kp
        self.ki=ki
        self.kd=kd

        self.previous_error=0.0
        self.integral=0.0

    #instructions
    def compute(self, setpoint, current_value, dt):
        error= setpoint-current_value
        self.integral += error*dt

        derivative= (error-previous_error)/dt
        self.previous_error=error

        output_signal= self.kp*error + self.ki*self.integral + self.kd*derivative
        return output_signal



height= 100.00
velocity= 0.00
acceleration= -9.81
dt= 0.01

#engine
mass= 100
thrust= 0.00
net_force= -mass*9.81

# how would you decide what dt is 

times= []
velocities= []
heights= []

accelerations=[]
thrusts= []


time= 0.00


while time < 20 :
    times.append(time)
    heights.append(height)
    velocities.append(velocity)

    accelerations.append(acceleration)
    thrusts.append(thrust)
    
    
    thrust= 981
    net_force= -mass*9.81+thrust
    acceleration= net_force/mass
   

    velocity = velocity + acceleration*dt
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




    