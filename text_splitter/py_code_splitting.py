from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
class Student:
  def __init__(self,name,age,grade):
    self.name = name
    self.age = age
    self.grade = grade #grade is a float (like 8.8 or 9.3)

  def get_details(self):
    return self.name

  def is_passing(self):
    return self.grade >= 6.0

#Example usage
student1 = Student("priya",15,9.0)

print(student1.get_details())
print(student1.is_passing())

if student1.is_passing():
  print("Pass")
else:
  print("Fail")
"""

splitter = RecursiveCharacterTextSplitter.from_language(
  language=Language.PYTHON,
  chunk_size=300,
  chunk_overlap=0
)

splits = splitter.split_text(text)

print("This is the len of split : " , len(splits))

for i,split in enumerate(splits):
  print(f"Chunk {i} of length {len(split)}:")
  print(split)
  print("-"*30)