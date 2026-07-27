sentence = input("Please enter a sentence: ")
uppercase_sentence = sentence.upper()
print(f"Uppercase: {uppercase_sentence}")
reversed_sentence = sentence[::-1]
print(f"reversed: {reversed_sentence}")
vowels = " aeiouAEIOU"
vowel_count = sum(1 for char in sentence if char in vowels)
print(f"Vowel Count: {vowel_count}")
hyphenated_sentence = sentence.replace(" ", "_")
print(f" Hypentated: {hyphenated_sentence}")