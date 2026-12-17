ds = []
while True:
    line = input().strip()
    if not line:
        continue
    chon = int(line)
    if chon == 1:
        k = int(input().strip())
        for _ in range(k):
            ten = input().strip()
            a,b,c = map(float,input().strip())
            ma = len(ds) + 1
            ds.append([ma,ten,a,b,c])
            print(k)
    elif chon == 2:
        id_sua = int(input().strip())
        ten_moi= input().strip()
        a_moi, b_moi, c_moi = map(float, input().split())
        for sv in ds:
            if sv[0] == id_sua:
                sv[1] = ten_moi
                sv[2] = a_moi
                sv[3] = b_moi
                sv[4] = c_moi
                break
            print(id_sua)
    elif chon == 3:
        ds.sort(key = lambda sv:(sv[2] + sv[3] +sv [4],sv[0]))
        for sv in ds:
            print(f"{sv[0]}{sv[1]}{sv[2]:.1f}{sv[3]:.1f}{sv[4]:.1f}")
        break