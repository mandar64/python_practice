env=str(input("Enter the environment u r working to assign tasks: "))
if env == "prod":
    print("dont deploy on friday")
elif env == "stg":
    print("deploy on anyday")
elif env == "dev":
    print("start optimising code")
elif env == "devops":
    print("check the broken pipeline")
else:
    print("take a leave")