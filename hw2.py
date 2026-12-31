
course_description = """  This comprehensive Python course is designed for beginners who want to master programming fundamentals. 
You will learn Python syntax, data structures, functions, and how to build real-world projects.  """

print("Length of the paragraph:", len(course_description))

print("First character:", repr(course_description[0]))
print("Last character:", repr(course_description[-1]))


print("\nPreview (first 50 characters):")
print(course_description[:50])

replaced_text = course_description.replace("Python", "PYTHON")
print("\nAfter replacing 'Python' with 'PYTHON':")
print(replaced_text)

lowercase_text = course_description.lower()
print("\nLowercase paragraph:")
print(lowercase_text)

trimmed_text = course_description.strip()
print("\nAfter removing leading/trailing whitespace:")
print(trimmed_text)

words = trimmed_text.split()
print("\nList of words:")
print(words)

if "course" in trimmed_text.lower():
    print("\nThe word 'course' was found in the paragraph.")

final_message = "The course description is {} characters long and has {} words.".format(
    len(trimmed_text), len(words)
)
print("\n" + final_message)