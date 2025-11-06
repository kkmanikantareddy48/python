unames=['rahul','sonia','mani','pranay','sai','santhosh']

def change_case(name):
    return name.upper()

new_user=list(map(change_case,unames))

print(unames)
print(new_user)
