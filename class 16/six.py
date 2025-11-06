unames=['mani','santhosh','pranay','lokesh','ashok','rajesh']

new_users=list(filter(lambda name:name.startswith('r'),unames))
print(unames)
print(new_users)