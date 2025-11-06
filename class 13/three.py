def outer():
    print("outer function started")

    def inner():
        print("inner fuction")

        inner()
        inner()


outer()