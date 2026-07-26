import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BOOK_URL = "https://www.biquge.tw/book/9665401/"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def get_html(url):
    r = requests.get(
        url,
        headers=HEADERS,
        timeout=10
    )

    r.encoding = "utf-8"

    return r.text



def get_chapters():

    html = get_html(BOOK_URL)

    soup = BeautifulSoup(
        html,
        "html.parser"
    )


    chapters = []


    for a in soup.find_all("a"):

        href = a.get("href")

        title = a.get("title")


        if href and title:

            if "第" in title:

                href = urljoin(
                    BOOK_URL,
                    href
                )

                chapters.append(
                    (
                        title,
                        href
                    )
                )


    return chapters



if __name__ == "__main__":

    html = get_html(BOOK_URL)

    print(html[:1000])


    chapters = get_chapters()


    print(
        "发现章节:",
        len(chapters)
    )


    print(chapters[:3])


    print(
        "发现章节:",
        len(chapters)
    )


    print(
        chapters[:3]
    )
