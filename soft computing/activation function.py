import numpy as np
import math
import matplotlib.pyplot as plt

class Activation_function:
  def __init__(self):
    self.X=np.linspace(-100,100,num=1000)
    self.X_axis=np.linspace(0,0,num=1000)

  def plotter(self,y):
    plt.plot(self.X,self.X_axis)
    plt.plot(self.X,y)
    plt.show()
    
  def hardLimit(self,n):
    if n<0:
      return 0
    else:
      return 1
      
  def symmetricalHardLimit(self,n):
    if n<0:
      return -1
    else:
      return 1

  def linear(self,n):
    return n

  def saturatingLinear(self,n):
    if n<0:
      return 0
    elif n>=0 and n<=1:
      return n
    else:
      return 1

  def symmetricalSaturatingLinear(self,n):
    if n<-1:
      return -1
    elif n>=-1 and n<=1:
      return n
    else:
      return 1
      
  def sigmoid(self,n):
    return (1/(1+pow(math.e,-n)))

  def tanH(self,n):
    return (pow(math.e,n)-pow(math.e,-n))/(pow(math.e,n)+pow(math.e,-n))

  def relu(self,n):
    if n<0:
      return 0
    else:
      return n

  def leakyRelu(self,n):
    return max(0.1*n,n)

  def softplus(self,n):
    return np.log(1+np.exp(n))
    
def main():
  print("Enter the value of weight :")
  weight=float(input())
  print("Enter the value of input:")
  Input=float(input())
  print("Enter the value of bias :")
  bias=float(input())
  n=weight*Input+bias
  print("\n\n\n")
  print("Now choose the activation function :")
  print("1. Hard Limit")  
  print("2. Symmetrical Hard Limit")  
  print("3. Linear")  
  print("4. Saturating Linear")  
  print("5. Symmetrical Saturating Linear")  
  print("6. Sigmoid")  
  print("7. TanH")  
  print("8. Rectified Linear (RELU)")  
  print("9. Leaky Rectified Linear (RELU)")  
  print("10. Softplus")  
  obj=Activation_function()
  print("\n\n")
  choice=int(input("Enter your choice : "))
  if choice==1:
    print("\n\nOutput using Hard Limit activitation function is ",obj.hardLimit(n))
    Y=list(map(obj.hardLimit,obj.X))
    plt.plot(n, obj.hardLimit(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==2:
    print("\n\nOutput using Symmetrical Hard Limit activitation function is ",obj.symmetricalHardLimit(n))
    Y=list(map(obj.symmetricalHardLimit,obj.X))
    plt.plot(n, obj.symmetricalHardLimit(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==3:
    print("\n\nOutput using Linear function is ",obj.linear(n))
    Y=list(map(obj.linear,obj.X))
    plt.plot(n, obj.linear(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==4:
    print("\n\nOutput using Saturating Linear function is ",obj.saturatingLinear(n))
    Y=list(map(obj.saturatingLinear,obj.X))
    plt.plot(n, obj.saturatingLinear(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==5:
    print("\n\nOutput using Symmetrical Saturating Linear function is ",obj.symmetricalSaturatingLinear(n))
    Y=list(map(obj.symmetricalSaturatingLinear,obj.X))
    plt.plot(n, obj.symmetricalSaturatingLinear(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==6:
    print("\n\nOutput using Sigmoid function is ",obj.sigmoid(n))
    Y=list(map(obj.sigmoid,obj.X))
    plt.plot(n, obj.sigmoid(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==7:
    print("\n\nOutput using TanH function is ",obj.tanH(n))
    Y=list(map(obj.tanH,obj.X))
    plt.plot(n, obj.tanH(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)
  if choice==8:
    print("\n\nOutput using Rectified Linear (RELU) function is ",obj.relu(n))
    Y=list(map(obj.relu,obj.X))
    plt.plot(n, obj.relu(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)     
  if choice==9:
    print("\n\nOutput using Leaky Rectified Linear (RELU) function is ",obj.leakyRelu(n))
    Y=list(map(obj.leakyRelu,obj.X))
    plt.plot(n, obj.leakyRelu(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)  
  if choice==10:
    print("\n\nOutput using Leaky Rectified Linear (RELU) function is ",obj.softplus(n))
    Y=list(map(obj.softplus,obj.X))
    plt.plot(n, obj.softplus(n), marker="o", markersize=5, markeredgecolor="red", markerfacecolor="green")
    obj.plotter(Y)


if __name__=="__main__":
  main()

