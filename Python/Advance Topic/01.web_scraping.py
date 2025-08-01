import requests
from bs4 import BeautifulSoup
import pandas as pd

def test1():
    url = "https://quotes.toscrape.com/"
    res = requests.get(url)
    res_text = res.text
    soup = BeautifulSoup(res_text,'lxml')
    data = soup.find_all("span",class_="text")
    for i in data:
        print(i.text)

def test2():
    page = 1
    while True:
        url = f"https://quotes.toscrape.com/page/{page}/"
        res = requests.get(url)
        if "No quotes found" in res.text:
            break
        res_text = res.text
        soup = BeautifulSoup(res_text,'lxml')
        data = soup.find_all("span",class_="text")
        for i in data:
            print(i.text)
        page +=1


def test3():
    listA = []
    for i in range(1, 4):
        url = f"https://quotes.toscrape.com/page/{i}/"
        res = requests.get(url)
        soup = BeautifulSoup(res.text, "lxml")
        data = soup.find_all("div", class_="quote")

        for item in data:
            text = item.find("span", class_='text').text
            author = item.find("small", class_="author").text
            listA.append({"text": text, "author": author})

    df = pd.DataFrame(listA)
    df.to_csv("quotes.csv", index=False)
    print("Saved to CSV file ✅")




def test4():
    listA = []
    for i in range(1, 4):
        url = f"https://quotes.toscrape.com/page/{i}/"
        res = requests.get(url)
        soup = BeautifulSoup(res.text, "lxml")
        data = soup.find_all("div", class_="quote")

        for item in data:
            text = item.find("span", class_='text').text
            author = item.find("small", class_="author").text
            listA.append({"text": text, "author": author})

    df = pd.DataFrame(listA)
    df.to_excel("quotes.xlsx", index=False)
    print("Saved to Excel file ✅")


def test5():
    listA= []

    for i in range(1,4):
        url = f"https://quotes.toscrape.com/page/{i}/"
        res = requests.get(url)
        res_txt = res.text
        soup = BeautifulSoup(res_txt,"lxml")
        data = soup.find_all("div",class_="quote")
        for i in data:
            text = i.find("span",class_="text").text
            author = i.find("small",class_="author").text
            tag_div = i.find("div",class_="tags")
            tags = [item.text for item in tag_div.find_all("a", class_="tag")]

            listA.append({"text": text, "author": author,"tags":tags})
    for item in listA:
        print(item)

def test6():
    url = "http://books.toscrape.com/"
    res = requests.get(url)
    soup = BeautifulSoup(res.text, "lxml")

    books = []

    items = soup.find_all("article", class_="product_pod")

    for item in items:
        title = item.h3.a["title"]
        price = item.find("p", class_="price_color").text
        rating_class = item.find("p", class_="star-rating")["class"]
        rating = rating_class[1]

        books.append({
            "title": title,
            "price": price,
            "rating": rating
        })


    for book in books:
        print(book)

test6()