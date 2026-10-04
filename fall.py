import matplotlib.pyplot as plt

height= 100.00
velocity= 0.00
gravity= -9.81
dt= 0.01
time= 0.00
# how would you decide what dt is 


while height >0:
    time.append(time)
    height.append(height)
    velocity.append(velocity)

    velocity = velocity + gravity*dt
    height = height + velocity*dt

   

print(height)
print(velocity)




    