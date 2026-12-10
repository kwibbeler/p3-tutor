import re
html = open("lessons/0001-context-and-memory.html", encoding="utf-8").read()
html = re.sub(r"<script[\s\S]*?</script>", "", html)
html = re.sub(r"<style[\s\S]*?</style>", "", html)
text = re.sub(r"<[^>]+>", " ", html)
words = text.split()
print(len(words))
