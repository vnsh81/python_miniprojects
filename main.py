# import requests
# from bs4 import BeautifulSoup
# import pandas as pd

# url="https://www.lexaloffle.com/bbs/?cat=7&carts_tab=1&#sub=2&mode=carts"
# res=requests.get(url)
# soup=BeautifulSoup(res.text,"html.parser")
# print(soup.prettify())
# games = soup.find_all("div", class_="game-card")[:100]
import requests
import re
import demjson3
import pandas as pd
from bs4 import BeautifulSoup
import time
import os

BASE_URL = "https://www.lexaloffle.com"
LISTING_URL = "https://www.lexaloffle.com/bbs/?cat=7&carts_tab=1#sub=2&mode=carts"


def extract_pdat():
    print("Fetching main listing page...")

    html = requests.get(LISTING_URL).text

    match = re.search(r"pdat=\[(.*?)\];", html, re.S)
    if not match:
        raise Exception("Could not find pdat array")

    raw_pdat = "[" + match.group(1) + "]"

    raw_pdat = raw_pdat.replace("`", '"')
    raw_pdat = re.sub(r',\s*,', ', null,', raw_pdat)
    raw_pdat = re.sub(r',(\s*[\]\}])', r'\1', raw_pdat)

    games = demjson3.decode(raw_pdat)

    return games[:100]


def scrape_thread_details(thread_id):
    url = f"{BASE_URL}/bbs/?tid={thread_id}"

    try:
        html = requests.get(url, timeout=15).text
        soup = BeautifulSoup(html, "html.parser")

        text = soup.get_text("\n", strip=True)

        description = text[:1000]

        code_blocks = soup.find_all("code")
        game_code = "\n".join(cb.get_text() for cb in code_blocks[:3]) if code_blocks else ""

        license_text = "N/A"
        if "license" in text.lower():
            idx = text.lower().find("license")
            license_text = text[idx:idx+200]

        comments = []
        comment_divs = soup.find_all("div", class_=re.compile("post"))
        for div in comment_divs[:5]:
            comment_text = div.get_text(" ", strip=True)
            if len(comment_text) > 20:
                comments.append(comment_text[:300])

        return {
            "description": description,
            "game_code": game_code,
            "license": license_text,
            "top_comments": comments
        }

    except Exception as e:
        print(f"Failed thread {thread_id}: {e}")
        return {
            "description": "",
            "game_code": "",
            "license": "",
            "top_comments": []
        }


def main():
    os.makedirs("output", exist_ok=True)

    games = extract_pdat()

    dataset = []

    for idx, game in enumerate(games):
        try:
            print(f"[{idx+1}/100] Processing: {game[2]}")

            thread_id = game[1]
            details = scrape_thread_details(thread_id)

            artwork = game[3]
            if artwork.startswith("/"):
                artwork = BASE_URL + artwork

            dataset.append({
                "name": game[2],
                "author": game[8],
                "game_artwork": artwork,
                "game_code": details["game_code"],
                "license": details["license"],
                "like_count": game[12],
                "game_description": details["description"],
                "top_5_comments": " || ".join(details["top_comments"])
            })

            # Save progress after each game
            pd.DataFrame(dataset).to_csv(
                "output/pico8_games.csv",
                index=False,
                encoding="utf-8-sig"
            )

            time.sleep(1)

        except Exception as e:
            print(f"Skipping game due to error: {e}")

    print("\nSaved 100-game dataset successfully!")
    print("Location: output/pico8_games.csv")


if __name__ == "__main__":
    main()