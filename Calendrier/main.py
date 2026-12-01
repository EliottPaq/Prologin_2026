N = int(input())
J = int(input())
const = 0
while J >0:
    if const >= N:
        const = 1
    else :
        const+=1
    J-= const
print(const)