#step1
print("Hello Student!✋Superman Session Project-1 shuru holo")

#STEP-2.
#Putting single data of a student in a dictionary
Student = {
    "name"    : "Md.Kajol Sarker",
    "math"    : 85,
    "english" : 78,
    "science" : 92
}

print(Student)
print(Student["name"])
print(Student["math"])


#STEP-3
#Putting all students data together (List of dictionaries)
Students = [
    {
        "name" : "Moin-Uddin Ahmed",
        "math" : 90,
        "eng ": 85,
        "scinece" : 92
    },
    {
        "name" : "Partho Kumar",
        "math" : 80,
        "eng ": 75,
        "scinece" : 80
    },
    {
        "name" : "Tamanna Riva",
        "math" : 79,
        "eng ": 69,
        "scinece" : 75    
    },
    {
        "name" : "Md.Kajol Sarker",
        "math" : 95,
        "eng ": 80,
        "scinece" : 88
    }
]

print("Total Students:" , len(Students))
print(Students)
print(Students[3]["name"])


#STEP-4
#Lets figure out total marks of each students.
for i in Students:
    i["total"] = i["math"] + i ["eng "] + i["scinece"]
    print(i["name"], "Total Marks:--", i["total"])  #check the marks of each students.


#STEP-5
#Now lets find out the topper.
highest = 0
topper =""
for i in Students:
    if i["total"] > highest:
        highest = i["total"]
        topper = i["name"]

print("Topper is:", topper, "with highst marks:", highest)


#STEP-6
#Lets print out th real report card
for i in Students:
    print('\n')
    print("********Report Card**********")
    print("Student Name:", i["name"])
    print("Math Marks:", i["math"])
    print("English Marks:", i["eng "])
    print("Science Marks:", i["scinece"])
    print("Total Marks:", i["total"])
    print("------------------------")
    
print("\nOverall Topper --:", topper, "with", highest)


