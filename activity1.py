class employee:
    def __init__(self):
        print('Employee hired.')
    def __del__(self):
        print('Destructor called, employee terminated.')
obj=employee()
del obj