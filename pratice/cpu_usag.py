import psutil
def get_cpu_usage():
    user_input=int(input("Enter the cpu usage: "))
    current_cpu=psutil.cpu_percent(interval=1)
    print("Current cpu usage is  ", current_cpu)
    if current_cpu > user_input:
        print("Alert email is sent")
    else:
        print("nothing to worry")

get_cpu_usage()            