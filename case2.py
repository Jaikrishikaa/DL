##Plot a 2D linear function
import numpy as np
import matplotlib.pyplot as plt
x=np.linspace(0,10,10)
y=np.linspace(0,10,10)
X,Y=np.meshgrid(x,y)
Z=2*X+5*Y
ax=plt.axes(projection="3d")
ax.plot_surface(X,Y,Z)
plt.show()


##Change intercept or bias and plot
import numpy as np
import matplotlib.pyplot as plt
x=np.array([1,2,3])
y=2*x
X,Y=np.meshgrid(x,y)
b=6
Z=4*X+5*Y+b
ax=plt.axes(projection="3d")
ax.plot_surface(X,Y,Z)
plt.show()


##Change slopes or weights and plot
import numpy as np
import matplotlib.pyplot as plt
x=np.array([1,2,3])
y=2*x+6
X,Y=np.meshgrid(x,y)
w1=4
w2=5
b=10
Z=w1*X+w2*Y+b
ax=plt.axes(projection="3d")
ax.plot_surface(X,Y,Z)
plt.show()