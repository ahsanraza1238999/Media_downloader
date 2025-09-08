import urls

def main():
    i = input("Enter URLs: ")
    u = urls.url(i)
    print(u)
    option(u)

def option(ur):
    b = ur[-1]
    c = b.split(" ")
    d = c[-1]
    try:
        if d[0]:
            pass
            return str(d)
    except IndexError:
        pass 
    
if __name__ == "__main__":
    main()