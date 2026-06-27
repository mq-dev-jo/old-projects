#!/usr/bin/env python3
# Web Scraper - University Project
# Yarmouk University - Networks & Security
# Mohammad Qarashah - 2021

import requests
from bs4 import BeautifulSoup

def scrape_page(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    return soup.get_text()

if __name__ == "__main__":
    url = input("Enter URL: ")
    print(scrape_page(url))
