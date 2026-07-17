def abc(nested_list):
    for row in nested_list:
        for num in row:
            if num == 2:
                print("当たり")
data = [
    [0,1,1,0,1,0],
    [1,0,1,0,1,0],
    [1,1,2,1,1,1],
 ]

abc(data)