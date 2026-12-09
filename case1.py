##Plot a 1D linear function
import numpy as np
import matplotlib.pyplot as plt
a=np.array([1,2,3])
b=2*a
plt.plot(a,b)
plt.show()


##Change the intercept or bias and plot
import numpy as np
import matplotlib.pyplot as plt
x=np.array([1,2,3])
b=10
y=5*x+b
plt.plot(x,y)
plt.show()


##Change slope or weight and plot
import numpy as np
import matplotlib.pyplot as plt
x=np.array([4,5,6])
w=3
b=5
y=w*x+b
plt.plot(x,y)
plt.show()