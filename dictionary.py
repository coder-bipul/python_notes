# student={
#     "name":"bipul",
#     "class":12,
#     "roll_number":32,
#     "subjects":["maths","science","computer"],
#     "marks":(45,34,33)
# }
# print(f"my name is {student['name']}\nI read in class{student['class']}\n my roll number is {student['roll_number']}")
# print(f"my marks in {student['subjects'] } is {student['marks']} respectivelly")
# # print(student)
# print(type(student))
# print(student['name'])
# print(student['subjects'])
# student["class"]="bachelor" #changing the value of class so mutable
# print(student)
#duplicate of values is not allowed
#we also can make a empty dictionary and later put values whenever we needed
# null_dict={}
# null_dict["name"]="bipul"
# print(null_dict)
# null_dict["profession"]="student"

# nested
profile={ 
    "name":"bipul",
    "subjects":{
        "maths":34,
        "science":35,
        "computer":40
    }
}
# print(profile)
# print(profile['subjects'])
# print(profile["subjects"]["computer"])
print(profile.keys())#returns all keys
print(profile.values())#returns all values
print(profile.items())#returns all the items in the profile
print(profile.get("name"))
profile.update({"class":"bachelor"})
print(profile)
