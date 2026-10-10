#AIM: keep the rocket upright using only the engine's tilt (thrust vector control), then steer it to a target position
#start the rocket tilted (20) and have it return to upright. Record how long it takes and how far the engine had to tilt
#fly to a target and hold
#comes down at a target spot

#rad, kgm^2, m, N

#r= lever arm
#delta= gimbal angle
#y= height

import math
import numpy as np
import matplotlib.pyplot as plt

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

        derivative= (error-self.previous_error)/dt
        self.previous_error=error

        output_signal= self.kp*error + self.ki*self.integral + self.kd*derivative
        return output_signal


#Setting target
target_angle= 0

#controller
pid1= PID_controller(kp=200,ki=0.4,kd=40)

angle= 0.35
torque= 0
dt=0.01
gravity= -9.81


angular_acceleration=0.00
angular_velocity= 0.00

#position + velocity + acceleration
x=0
y=100

vx=0
vy=0

ax= 0
ay=0


#engine
mass= 100
inertia= 75
r= 1.5
thrust= 981
delta= 0.00

#
tx= 0
ty=981


times= []
angles= []
deltas= []


angular_accelerations=[]
angular_velocities=[]


#path plot
xs=[]
ys=[]


time= 0.00


while time < 20 :
    times.append(time)
    angles.append(angle)

    deltas.append(delta)
    
    delta= pid1.compute(target_angle, angle, dt)
    delta= max(-0.17, min(delta, 0.17))

    angular_accelerations.append(angular_acceleration)
    angular_velocities.append(angular_velocity)
    xs.append(x)
    ys.append(y)


    #torque= np.sin(delta)*r*thrust
    
    ax= np.sin(angle+delta)*(thrust/mass)
    ay= np.cos(angle+delta)*(thrust/mass) - gravity
    angular_acceleration= (thrust*r*(np.sin(delta)))/inertia

    vx += ax*dt
    vy += ay*dt
    angular_velocity += angular_acceleration*dt

    x+= vx*dt
    y+= ay*dt

    angle +=angular_velocity*dt

    time += dt



#Plotting graphs
plt.figure(figsize=(10,5))
plt.plot(times, angles)
plt.xlabel("time")
plt.ylabel("angle")
plt.show()

plt.plot(times, ys)
plt.show()
