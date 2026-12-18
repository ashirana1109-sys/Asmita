try:
    x=10/2
    
except ZeroDivisionError:
    print("error")

else:
    print(x)
finally:
    print("code excuted")