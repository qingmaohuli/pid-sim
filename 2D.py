#AIM: keep the rocket upright using only the engine's tilt (thrust vector control), then steer it to a target position
#start the rocket tilted (20) and have it return to upright. Record how long it takes and how far the engine had to tilt
#fly to a target and hold
#comes down at a target spot
#矫正角度同时下落到设定高度且悬浮在此设定高度

#rad, kgm^2, m, N


#ATTITUDE CONTROLLER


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
target_angle= 0.0
target_height=50.0

#controllers
pid1= PID_controller(kp=0.2,ki=0.04,kd=0.08)
pid2= PID_controller(kp=20,ki=0.4,kd=40)

#Rocket + environment specs
mass= 100
inertia= 75
r= 1.5
gravity=9.81
dt=0.01


#Initial States
angle= 0.35
angular_acceleration=0.00
angular_velocity= 0.00

x=0
y=100

vx=0
vy=0

ax= 0
ay=0

delta=0.00
thrust=981



#data log
times= []
angles= []
deltas= []
heights= []
thrusts= []



#path plot
xs=[]



time= 0.00


while time < 30 :
    times.append(time)
    angles.append(angle)
    deltas.append(delta)
    heights.append(y)
    thrusts.append(thrust)
    xs.append(x)
   
    

    # 1. Attitude control
    delta= pid1.compute(target_angle, angle, dt)
    delta= max(-0.17, min(delta, 0.17))

    # 2. Altitude control
    thrust_correction= pid2.compute(target_height, y, dt)
    thrust= 981+ thrust_correction
    thrust = max(0.00, min(thrust, 2000))

    # 3. Calculations
    ax= np.sin(angle+delta)*(thrust/mass)
    ay= np.cos(angle+delta)*(thrust/mass) - gravity
    angular_acceleration= (thrust*r*(np.sin(delta)))/inertia

    vx += ax*dt
    vy += ay*dt
    angular_velocity += angular_acceleration*dt

    x+= vx*dt
    y+= vy*dt

    angle +=angular_velocity*dt

    time += dt



#Plotting graphs
plt.figure(figsize=(10,5))
plt.plot(times, angles)
plt.xlabel("time")
plt.ylabel("angle")
plt.show()

plt.plot(times, heights)
plt.show()

plt.plot(times, deltas)
plt.show()


import pandas as pd
attitude_data= {'Time':times, 'delta': deltas, 'angle': angles}
df1= pd.DataFrame(attitude_data)
df1.to_csv("Attitude results.csv")

altitude_data= {'Time':times, 'thrust': thrusts, 'height': heights}
df2= pd.DataFrame(altitude_data)
df2.to_csv("Altitude results.csv")
