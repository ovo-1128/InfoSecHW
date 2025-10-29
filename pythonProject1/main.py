class Node:
    def __init__(self, coef, exp):
        self.coef = coef
        self.exp = exp
        self.prev = None
        self.next = None
def insert_at_beginning(head,coef,exp):#建立新節點
    new_node = Node(coef,exp)
    new_node.next = head
    if head:
        head.prev = new_node
    return new_node
head = None
def Read():#讀檔並回傳檔案內容
    f=open("poly-1.txt",'r')
    w=f.read().split("\n")
    f.close()
    return w
def addnumber(head1,head2):#兩個list相加
    head3=None
    while head1 !=None:
        if(head1 == None):
                head3=insert_at_beginning(head3,head1.coef,head1.exp)
                head1=head1.next
        while head2 !=None:
            if(head1 == None):
                head3=insert_at_beginning(head3,head2.coef,head2.exp)
                head2=head2.next
            elif(head1.exp==head2.exp):
                head3=insert_at_beginning(head3,head1.coef+head2.coef,head1.exp)
                head1=head1.next
                head2=head2.next
            elif(head1.exp>head2.exp):
                head3=insert_at_beginning(head3,head1.coef,head1.exp)
                head1=head1.next
            elif(head1.exp<head2.exp):
                head3=insert_at_beginning(head3,head2.coef,head2.exp)
                head2=head2.next
    return head3
def subnumber(head1,head2):#兩個list相減
    head3=None
    while head1 !=None:
        if(head1 == None):
                head3=insert_at_beginning(head3,head1.coef,head1.exp)
                head1=head1.next
        while head2 !=None:
            if(head1 == None):
                head3=insert_at_beginning(head3,head2.coef,head2.exp)
                head2=head2.next
            elif(head1.exp==head2.exp):
                head3=insert_at_beginning(head3,head1.coef-head2.coef,head1.exp)
                head1=head1.next
                head2=head2.next
            elif(head1.exp>head2.exp):
                head3=insert_at_beginning(head3,head1.coef,head1.exp)
                head1=head1.next
            elif(head1.exp<head2.exp):
                head3=insert_at_beginning(head3,head2.coef,head2.exp)
                head2=head2.next
    return head3
def mulnumber(head1,head2):#兩個list相乘
    head3=None
    while head1 !=None:
        headt=head2
        while headt!=None:
            if(head3!=None):
                headtt=head3
                a=0
                while(headtt!=None):
                    if(headtt.exp==head1.exp+headt.exp):
                        headtt.coef+=head1.coef*headt.coef
                        a=1
                    headtt=headtt.next
                if(a==0):
                    head3=insert_at_beginning(head3,head1.coef*headt.coef,head1.exp+headt.exp)
            else:
                head3=insert_at_beginning(head3,head1.coef*headt.coef,head1.exp+headt.exp)
            headt=headt.next
        head1=head1.next
    return head3
def printnumber1(head):#用字串將多項式的值串起來，多項式為降冪
    s=''
    y=head.exp
    while head !=None:
        if(head.coef!=0):#假如係數不是0
            if(head.exp==0):#假如次方是0
                if(head.coef<0):#假如係數小於0
                    s=s+str(head.coef)
                else:
                    s=s+"+"+str(head.coef)
            elif(head.exp==1):#假如次方是1
                if(head.coef<0):
                    s=s+str(head.coef)+"x"
                elif(head.coef==1):
                    s=s+"+"+"x"
                else:
                    s=s+"+"+str(head.coef)+"x"
            elif(head.coef==1):#假如係數是1
                if(head.exp==0):
                    s=s+"+"+"1"
                else:
                    s=s+"+"+"x^"+str(head.exp)
            elif(head.coef<0):#假如係數小於0
                s=s+str(head.coef)+"x^"+str(head.exp)
            elif(head.next!=None and head.exp==y):#假如下一項非空而且次方數為最高次方
                s=s+str(head.coef)+"x^"+str(head.exp)
            else:
                s=s+"+"+str(head.coef)+"x^"+str(head.exp)
        head=head.next
    return s
def printnumber2(head):#用字串將多項式的值串起來，多項式為升冪
    s=''
    while head !=None:
        if(head.coef!=0):
            if(head.next!=None and head.exp==0):#假如下一項非空而且次方數為0
                if(head.coef<0):
                    s=str(head.coef)+s
                else:
                    s="+"+str(head.coef)+s
            elif(head.exp==1):#次方數為1
                if(head.coef<0):
                    s=str(head.coef)+"x"+s
                elif(head.coef==1):
                    s="x"+s
                else:
                    s="+"+str(head.coef)+"x"+s
            elif(head.coef==1):#係數為1且次方數非0
                if(head.exp==0):
                    s="1"+s
                else:
                    s="x^"+str(head.exp)+s
            elif(head.coef<0):#係數小於0且次方數非0
                s=str(head.coef)+"x^"+str(head.exp)+s
            elif(head.next!=None):#假如下一項非空而且次方數非0
                s="+"+str(head.coef)+"x^"+str(head.exp)+s
            else:
                s=str(head.coef)+"x^"+str(head.exp)+s
        head=head.next
    return s
user="+"
while(user!="end"):
    head1=None
    head2=None
    n=[]
    print("自行輸入兩個多項式(input)或讀取檔案取得多項式(read)")
    mode=input()
    while(mode!="read" and mode!="input"):
        print("輸入錯誤!請重新輸入")
        mode=input()
    if(mode=="read"):
        n=Read()
    elif(mode=="input"):
        print("次方根請用^表示;乘號請用x表示")
        for i in range(2):
            print("請輸入第",i+1,"個方程式: ",end="")
            n.append(input())
    for j in range(len(n)):#一個一個字串分解，改為用,替代，如果是正號就改為,，負號改為,-，次方部分如果為負，則跳過
        n[j]=list(n[j])
        for i in range(len(n[j])):
            if(n[j][i-1]!="^" and n[j][i]=="+"):
                n[j][i]=","
            elif(n[j][i-1]!="^" and n[j][i]=="-"):
                n[j][i]=",-"
        n[j]=''.join(n[j])
    j1_exp=[]
    j1=[]
    for j in n[0].split(","):#用,分開並紀錄在array裡
        j1.append(list(map(int,j.split("x^"))))
        if(len(list(map(int,j.split("x^"))))==1):
            j1_exp.append(0)
        else:
            j1_exp.append(int(j.split("x^")[-1]))
    for k in range(min(j1_exp),max(j1_exp)+1):#以大到小降冪儲存
        if(k in j1_exp):
            head1= insert_at_beginning(head1,j1[j1_exp.index(k)][0],k)
        else:
            head1 = insert_at_beginning(head1,0,k)
    j2_exp=[]
    j2=[]
    for j in n[1].split(","):#用,分開並紀錄在array裡
        j2.append(list(map(int,j.split("x^"))))
        if(len(list(map(int,j.split("x^"))))==1):
            j2_exp.append(0)
        else:
            j2_exp.append(int(j.split("x^")[-1]))
    for k in range(min(j2_exp),max(j2_exp)+1):#以大到小降冪儲存
        if(k in j2_exp):
            head2= insert_at_beginning(head2,j2[j2_exp.index(k)][0],k)
        else:
            head2 = insert_at_beginning(head2,0,k)
    print("\n選擇進行的運算:")
    print("加(+)、減(-)、乘(x)、結束(end)\n>",end="")
    user=input()
    while(user!="+" and user!="-" and user!="x" and user!="end"):
        print("輸入錯誤!請重新輸入")
        user=input()
    if(user=="+"):
        print("("+printnumber1(head1),")+(",printnumber1(head2),")=",printnumber2(addnumber(head1,head2)),sep='')
    elif(user=="-"):
        print("("+printnumber1(head1),")-(",printnumber1(head2),")=",printnumber2(subnumber(head1,head2)),sep='')
    elif(user=="x"):
        print("("+printnumber1(head1),")+(",printnumber1(head2),")=",printnumber2(mulnumber(head1,head2)),sep='')