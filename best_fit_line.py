"""import of mpl pyplot package for plotting"""
import matplotlib.pyplot as plt
import datetime

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23]
y = [87.2, 86.4, 87.0, 86.8, 85.4, 86.0, 85.6, 85.2, 85.6, 85.6, 85.4, 85.6, 84.0, 85.0, 84.4, 84.0, 82.8, 83.8, 83.0, 83.2, 83.6, 83.8, 83.4]

new_y = [0] * len(x)
error = [0] * len(x)

def line_equation(x1,y1,x2,y2):
    """Function for calculation of gradient and y intercept given two points"""
    grad = (y2-y1)/(x2-x1)
    y_int = y1-grad*x1
    return grad, y_int

def new_y_list(grad, y_int):
    """Function for calculation of y values of the best fit line for each x coordinate"""
    for i, x_val in enumerate(x):
        new_y[i]=grad*x_val+y_int
    return new_y

def error_calc(y_new):
    """Function for calculation of error between best fit line and real y values"""
    for i in range(len(x)):
        error[i] = y_new[i]-y[i]
    err_tot = sum(error)
    err_tot_abs = sum(abs(val) for val in error)
    return error, err_tot, err_tot_abs

def plot_fit_line_and_error(best_fit_line_name, col):
    """Function for plotting of best fit lines and errors"""
    legend_string = f'{best_fit_line_name} best fit line.\nError Total: {error_total:.3f}, Absolute Error Total: {error_total_absolute:.3f}'
    ax1.plot((x[0],x[-1]), (new_y[0], new_y[-1]), col, linestyle='dashed', label = legend_string) # plot best fit line
    for i in range(len(x)):
        ax1.plot((x[i],x[i]),(y[i],new_y[i]), col, linestyle='dotted')

fig = plt.figure()
ax1 = fig.add_subplot(111)
ax1.scatter(x, y, s=10, c='b', label='original points')

# Start to end best fit line
gradient, y_intercept = line_equation(x[0],y[0],x[-1],y[-1])
new_y = new_y_list(gradient, y_intercept)
error, error_total, error_total_absolute = error_calc(new_y)
plot_fit_line_and_error("Start & End",'g')

# first half / last half best fit line
first_half_x = x[:len(x)//2]
first_half_y = y[:len(y)//2]
last_half_x = x[len(x)//2:]
last_half_y = y[len(y)//2:]

first_half_x_avg = sum(first_half_x)/len(first_half_x)
first_half_y_avg = sum(first_half_y)/len(first_half_y)
last_half_x_avg = sum(last_half_x)/len(last_half_x)
last_half_y_avg = sum(last_half_y)/len(last_half_y)

gradient, y_intercept = line_equation(first_half_x_avg, first_half_y_avg, last_half_x_avg, last_half_y_avg)
new_y = new_y_list(gradient, y_intercept)
error, error_total, error_total_absolute = error_calc(new_y)
plot_fit_line_and_error("Half Average",'r')

# iterative best fit line
gradient, y_intercept = line_equation(x[0],y[0],x[-1],y[-1]) # use first and last points as first guess
new_y = new_y_list(gradient, y_intercept)
error, error_total, error_total_absolute = error_calc(new_y)

first_half_error = error[:len(error)//2]
last_half_error = error[len(error)//2:]
first_half_error_avg = sum(first_half_error)/len(first_half_error)
last_half_error_avg = sum(last_half_error)/len(last_half_error)
error_diff = last_half_error_avg-first_half_error_avg # this error calculation should  mean the iterative result gets to a result similar to the half average method

num_loops = 0 # initialise loop tracking variable
iterator_limit = 310 # set limit of iterator while loop

while abs(error_diff)>0.005 and num_loops<iterator_limit: # this levels the gradient out such that it makes the first and last half errors equivalent
    if last_half_error_avg>first_half_error_avg+0.005:
        gradient-=0.0005
    elif last_half_error_avg<first_half_error_avg-0.005:
        gradient+=0.0005
    new_y = new_y_list(gradient, y_intercept)
    error, error_total, error_total_absolute = error_calc(new_y)
    first_half_error = error[:len(error)//2]
    last_half_error = error[len(error)//2:]
    first_half_error_avg = sum(first_half_error)/len(first_half_error)
    last_half_error_avg = sum(last_half_error)/len(last_half_error)
    error_diff = last_half_error_avg-first_half_error_avg
    num_loops+=1

if num_loops >= iterator_limit:
    print(f'Unable to converge within iterator limit of {iterator_limit}')

y_intercept-=error_total/len(x) # Once line has correct steepness, the y intercept is manipulated to reduce total error to zero
new_y = new_y_list(gradient, y_intercept)
error, error_total, error_total_absolute = error_calc(new_y)
first_half_error = error[:len(error)//2]
last_half_error = error[len(error)//2:]
first_half_error_avg = sum(first_half_error)/len(first_half_error)
last_half_error_avg = sum(last_half_error)/len(last_half_error)
error_diff = last_half_error_avg-first_half_error_avg
print(num_loops)
plot_fit_line_and_error("Iterative",'m')
plt.legend(loc='best')
plt.xlabel('Sample Point #')
plt.ylabel('Weight (kg)')
plt.show()
