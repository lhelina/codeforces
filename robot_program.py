def robotprogram():
    t=int(input())
    for _ in range(t):
        n, x, k = map(int, input().split())       
        s=input()
        pos=x
        count=0
        i=0
        while (k>0):
            if s[i]=='L':
                pos-=1
            else:
                pos+=1
            k-=1
            i+=1    
            if pos==0:    
                count+=1
                i=0 
            if i==n:
                if pos!=0:
                    break
                i=0             
        print(count)   
if __name__ == "__main__":
    robotprogram()
                     

            
            
