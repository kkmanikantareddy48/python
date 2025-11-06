fp1=open("abc.txt",'r')
#fp2=open("data.txt","w")

print(fp1.readable())   #True
print(fp1.writable())   #False 
print(fp1.name)         #abc.txt
print(fp1.mode)         #r
print(fp1.closed)     #false