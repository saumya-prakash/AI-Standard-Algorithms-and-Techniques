# Take the inputs
x1 = int(input("Enter x1: "))
x2 = int(input("Enter x2: "))

if x1 not in (0, 1) or x2 not in (0, 1):
    print("x1, x2 can only take 0 or 1")
    exit(1)

# the weights
w1 = -1
w2 = 1.5
w3 = 1.5
w4 = -1
w5 = 1
w6 = 1

# the thresholds
theta1 = 1
theta2 = 1
theta3 = 0.5


# Summation in the first layer
s1 = x1*w1 + x2*w3
s2 = x1*w2 + x2*w4

a = 0
b = 0

# activation for one layer
if(s1 > theta1):
    a = 1
if(s2 > theta2):
    b = 1

# summation for the output neuron
s3 = a*w5 + b*w6

# activation at the output neuron
y = 0   
if(s3 > theta3):
    y = 1

print("Result =", y)

