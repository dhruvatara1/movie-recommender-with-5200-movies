import urllib.request, json

# Test recommend endpoint
r = urllib.request.urlopen('http://127.0.0.1:5000/api/recommend?title=Inception')
data = json.loads(r.read())
print("Movie:", data["movie"]["title"])
print("Recommendations:")
for i, x in enumerate(data["recommendations"]):
    print(f"  {i+1}. {x['title']} ({x['year']}) - {x['similarity']*100:.1f}% match")

print("\n--- Search test ---")
r2 = urllib.request.urlopen('http://127.0.0.1:5000/api/search?q=dark')
results = json.loads(r2.read())
for m in results:
    print(f"  {m['title']} ({m['year']})")
