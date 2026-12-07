def hinh_chu_nhat(dai, rong):
    for i in range(rong):
        print('*' * dai)


dai, rong = map(int, input().split())
hinh_chu_nhat(dai, rong)
