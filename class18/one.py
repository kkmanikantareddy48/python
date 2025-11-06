def user_module():
    def login():
        print('login succes')
    def logout():
        print('log out')
    return 100
x=user_module()
print(x)

              