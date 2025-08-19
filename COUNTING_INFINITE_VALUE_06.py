# a="123"
# sum=0
# for i in a:
#     x=ord(i)-ord('0')
#     sum=sum*10+x
# print(sum)


a="123"
b=[int(i) for i in a]
sum=0
for i in b:
    sum=sum*10+i
print(sum)