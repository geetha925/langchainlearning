from pydantic import BaseModel,EmailStr,Field

#from langchain_groq.chat_models import ChatGroq
#from dotenv import load_dotenv
#from typing import TypedDict,Annotated,Optional  
#load_dotenv()

#model_llm=ChatGroq(model="openai/gpt-oss-120b")
class student(BaseModel):
  name:str='Geetha'
  age:int=None 
  #email:EmailStr
  cgpa:float=Field(gt=0,lt=10 ,default=6,description='A demical value representing the cgpa of the student')

new_student={'age':'20', 'cgpa':5}
student=student(**new_student)
student_dict=dict(student)
print(student_dict['age'])
sudent_json=student.model_dump_json()
