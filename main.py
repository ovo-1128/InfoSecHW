again = input('input 1 for Binary to integer number ,press 2 for integer to Binary number : ')
if again == '1':
    binToInt = input('請輸入一個二進位數：')
    ans = int(binToInt,2)
    print(ans)
elif again == '2':
    intToBin = bin(int(input('請輸入一個十進位數：')))
    print(intToBin)
else:
    print('input wrong number')