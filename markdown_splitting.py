from langchain_text_splitters import RecursiveCharacterTextSplitter,Language

text = """  
class student:
    def __init__(self,name,age,grade):
      self.name = name
      self.age= age
      self.grade= grade
    def get_details(self):
      return self.name

    def is_passing():
      return self.grade >= 6.0


# Example usage
student1 =Student("Ali",22,7.9)
print(student1.get_details())

if student1.is_passing():
  print("Student is passing.")
else:
  print("Student is not passing")  

"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language= Language.PYTHON,
    chunk_size = 300,
    chunk_overlap = 0
)
result = splitter.split_text(text)
print(len(result))
print(result[0])