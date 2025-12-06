def two_longest(words):
	first = None
	second = None
	for w in words:
		if first is None:
			first = w
			continue
		if len(w) > len(first):
			second = first
			first = w
		elif len(w) == len(first):
			if second is None:
				second = w
		else:
			if second is None or len(w) > len(second):
				second = w
	return first, second


if __name__ == "__main__":
	words = ["dasturlash", "kitob", "shunday", "kompyuter", "ilm", "maktab"]
	a, b = two_longest(words)
	print(f"1-chi eng uzun so'z: {a}")
	print(f"2-chi eng uzun so'z: {b}")
