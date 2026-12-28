movies = [
    {"title": "Inception", "rating": 8.8, "year": 2010},
    {"title": "Dangal", "rating": 8.4, "year": 2016},
    {"title": "3 Idiots", "rating": 8.4, "year": 2009},
    {"title": "Coco", "rating": 8.4, "year": 2017},
]
def average_rating(items):
    total = sum(m["rating"] for m in items)
    return round(total/len(items), 2)

def top_movie(items):
    return max(items, key=lambda m: m["rating"])

if __name__ == "__main__":
    print("Movie Analysis Report")
    print("------------------------")
    print(f"Total movies: {len(movies)}")
    print(f"Average rating: {average_rating(movies)}")
    best = top_movie(movies)
    print(f"Top movies: {best['title']} ({best['rating']})")