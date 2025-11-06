def user_module(name,states):
    def login():
        print("login success")
    def logout():
        print("logout success")

    if statues==true:
        return login 
    else:
        return logout

    inner=user_module("va",True)
    inner()        