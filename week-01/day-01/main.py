# # Remove unnecessary spaces from text
# def clean_text(text:str)-> str:
#     return text.strip().lower().replace('\n', ' ')

# cleaned_text = clean_text("  Hello World! \n This is a test. i want to go Nagpur ")

# print(cleaned_text)  # Output: "hello world! this is a test. i want to go nagpur"


# #Count Wovels in a string
# def count_vowels(text:str)-> int:
#     vowels = 'aeiou'
#     count = 0
#     for char in text.lower():
#         if char in vowels:
#             count += 1
#     return count

# count = count_vowels("Hello World! This is a test. I want to go Nagpur")
# print(count)  # Output: 13


from text_utils import clean_text, count_words

question = "  What is RAG?  "

print(clean_text(question))
print(count_words(question))