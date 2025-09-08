def main():
    urls = input("Enter urls: ")
    a = url(urls)
    print(a)
       
def url(url_input):
    url = []
    sep_url = url_input.split("https:")
    sep_url.remove('')
    
    for u in sep_url:
        url.append(f"https:{u}")
            
    return url

if __name__ == "__main__":
    main()