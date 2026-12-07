from pydantic import AnyUrl

urls = [
    "https://github.com/TanishBadhan",
    "https://githubcom/TanishBadhan",
    "githubcom/TanishBadhan",
    "not-a-url"
]

for url in urls:
    try:
        print(AnyUrl(url))
    except Exception as e:
        print("INVALID URL:", url, e)