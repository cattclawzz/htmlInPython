
def makeList(a = 26,
             b = 3,
             c = 26,
             d = 26,):
    
    for i in range(65,a+65):
        print(f"\t-{chr(i)}")
        
        for j in range(1, b+1):
            print(f"\t\t{j}:{chr(i)}{j}")
            
            for k in range(97,c+97):
                print(f"\t\t\t-{chr(i)}{j}{chr(k)}")

                for l in range(97,d+97):
                    print(f"\t\t\t\t-{chr(i)}{j}{chr(k)}{chr(l)}")

def makeListHtml(a = 26,
             b = 10,
             c = 26,
             d = 26,):

    with open(".\\htmlList.html", "w") as f:
        print("<ul>", file=f)
        
        for i in range(65,a+65):
            print(f"\t<li>{chr(i)}</li>", file=f)
            
            print("\t<ol>", file=f)
            
            for j in range(1, b+1):
                print(f"\t\t<li>{chr(i)}{j}</li>", file=f)

                print("\t\t<ul>", file=f)
                
                for k in range(97,c+97):
                    print(f"\t\t\t<li>{chr(i)}{j}{chr(k)}</li>", file=f)

                    print(f"\t\t\t<ul>", file=f)

                    for l in range(97,d+97):
                        print(f"\t\t\t\t<li>{chr(i)}{j}{chr(k)}{chr(l)}</li>", file=f)
                        
                    print(f"\t\t\t</ul>", file=f)
                        
                print("\t\t</ul>", file=f)

            print("\t</ol>", file=f)

        print("</ul>", file=f)

print("Loading...")
makeListHtml()
print("Done!")
